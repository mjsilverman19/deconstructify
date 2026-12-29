// Takes new links apart for the public site. It keeps the API key private, limits daily use,
// and saves each finished breakdown so the next visitor gets it at once.
import { DurableObject } from 'cloudflare:workers';
import { probe, probePaper, probeRepo, probeText, numbered, publicUrl } from './probe.js';
import { takeApartPrompt, deeperPrompt } from './prompts.js';

const DAY = 86400000;
const KEEP = 30 * DAY;

export default {
  async fetch(req, env) {
    const origin = req.headers.get('origin') || '';
    const allowed = env.ALLOWED_ORIGINS.split(',').map(s => s.trim());
    const cors = { 'access-control-allow-origin': allowed.includes(origin) ? origin : allowed[0], vary: 'origin' };
    const path = new URL(req.url).pathname;
    if (req.method === 'OPTIONS') {
      return new Response(null, { headers: { ...cors, 'access-control-allow-methods': 'POST', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '86400' } });
    }
    if (req.method === 'GET' && path === '/') return Response.json({ service: 'deconstructify', ready: Boolean(env.ANTHROPIC_API_KEY) }, { headers: cors });
    if (req.method === 'GET' && path === '/recent') {
      const res = await env.GATE.get(env.GATE.idFromName('main')).fetch(req);
      return new Response(res.body, { headers: { ...cors, 'content-type': 'application/json', 'cache-control': 'public, max-age=30' } });
    }
    if (req.method !== 'POST' || !['/take-apart', '/deeper'].includes(path)) return fail('not_found', 404, cors);
    if (!allowed.includes(origin)) return fail('bad_origin', 403, cors);
    const res = await env.GATE.get(env.GATE.idFromName('main')).fetch(req);
    const out = new Response(res.body, res);
    for (const [k, v] of Object.entries(cors)) out.headers.set(k, v);
    return out;
  },
};

const fail = (code, status, headers = {}) => Response.json({ code }, { status, headers });
const text = (v, max) => (typeof v === 'string' ? v.slice(0, max).trim() : '');

function cleanLink(v) {
  if (!v) return '';
  const u = publicUrl(text(v, 250));
  if (!u) return null;
  u.hash = '';
  return u.href;
}
const cacheKey = link => {
  const u = new URL(link);
  return 'p7:' + u.hostname.replace(/^www\./, '') + u.pathname.replace(/\/+$/, '') + u.search;
};
// A breakdown is worth saving when it has a title and at least three parts.
const finished = t => {
  const rows = t.split('\n').filter(l => l.trim()[0] === '{');
  return rows.filter(l => /"name"\s*:/.test(l)).length >= 3 && rows.some(l => /"title"\s*:/.test(l));
};

// The home page lists recent projects. A listing needs a public address without private parts, and a breakdown with real evidence.
function listing(link, t) {
  const u = new URL(link), path = u.pathname.replace(/\/+$/, ''), repo = /(^|\.)github\.com$/.test(u.hostname), paper = /(^|\.)arxiv\.org$/.test(u.hostname);
  if (u.search || (repo ? !/^\/[\w.-]+\/[\w.-]+$/.test(path) : paper ? !/^\/(abs|pdf|html)\//.test(path) : !/^(\/[a-z][a-z-]{0,30})?$/i.test(path))) return null;
  const rows = t.split('\n').map(l => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
  const head = rows.find(o => o.title), parts = rows.filter(o => o.name && o.how), all = (rows.find(o => o.probe)?.probe.scan || []).flatMap(b => b.l);
  if (!head || parts.length < 4 || parts.filter(p => p.kind === 'guess').length > parts.length / 2 || (head.list !== true && !((repo || paper) && head.list === undefined))) return null;
  const line = parts.map(p => all[p.at] || p.line).find(Boolean) || '';
  return { link, title: text(head.title, 50), line: text(line, 90), signals: parts.length, opens: 0, at: Date.now() };
}

// One object handles every request, so the daily count is exact.
export class Gate extends DurableObject {
  async fetch(req) {
    const kind = new URL(req.url).pathname.slice(1);
    if (kind === 'recent') {
      const list = await this.ctx.storage.get('recent') || [], hide = (this.env.HIDE || '').toLowerCase().split(',').map(s => s.trim()).filter(Boolean);
      return Response.json({ items: list.filter(x => Date.now() - x.at < KEEP && !hide.some(h => (x.title + ' ' + x.link).toLowerCase().includes(h))).slice(0, 24) });
    }
    const raw = await req.text();
    if (raw.length > 12000) return fail('bad_request', 400);
    let body;
    try { body = JSON.parse(raw); } catch { return fail('bad_request', 400); }

    let make, save = '', link = '';
    if (kind === 'take-apart') {
      link = cleanLink(body?.link);
      const about = text(body?.about, 1500);
      if (link === null || (!link && !about)) return fail('bad_request', 400);
      if (link && !about) {
        save = cacheKey(link);
        const hit = await this.ctx.storage.get(save);
        if (hit && Date.now() - hit.at < KEEP) await this.list(link, hit.text, await this.visitor(req.headers.get('cf-connecting-ip') || 'unknown'));
        if (hit && Date.now() - hit.at < KEEP) return new Response(hit.text, { headers: { 'content-type': 'text/plain; charset=utf-8', 'x-saved': '1' } });
      }
      make = (evidence, again) => takeApartPrompt({ link, about, mode: 'open', evidence, again });
    } else {
      const d = { title: text(body?.title, 80), url: cleanLink(body?.url) || '', what: text(body?.what, 300), trail: text(body?.trail, 400), how: text(body?.how, 600), listed: text(body?.listed, 3000) };
      if (!d.title || !d.trail) return fail('bad_request', 400);
      link = d.url;
      make = evidence => deeperPrompt({ ...d, mode: 'open', evidence: evidence && { found: evidence.found } });
    }
    if (!this.env.ANTHROPIC_API_KEY) return fail('server', 503);

    const who = await this.visitor(req.headers.get('cf-connecting-ip') || 'unknown');
    const refused = await this.count(who, 1);
    if (refused) return Response.json({ code: refused, limit: Number(refused === 'daily_limit' ? this.env.DAILY_LIMIT : this.env.VISITOR_LIMIT) }, { status: 429 });

    const stop = new AbortController(), pipe = new TransformStream(), out = pipe.writable.getWriter(), enc = new TextEncoder();
    const say = t => out.write(enc.encode(t));
    this.ctx.waitUntil((async () => {
      let counted = true;
      const refund = async () => { if (counted) { counted = false; await this.count(who, -1); } };
      try {
        // First read the site's own files. The visitor sees what was found while Claude works.
        let found = null;
        if (link) {
          const key = 'e4:' + cacheKey(link), kept = await this.ctx.storage.get(key), old = kept && Date.now() - kept.at < DAY ? kept : null;
          // A paper gives its formulas and a repository its source. For other hosts of papers, the site's own files say nothing useful.
          const host = new URL(link).hostname;
          const read = /(^|\.)arxiv\.org$/.test(host) ? probePaper : host === 'github.com' ? probeRepo : /(^|\.)(gitlab\.com|openreview\.net|doi\.org|biorxiv\.org|huggingface\.co)$/.test(host) ? null : probe;
          found = old ? old.found : read && await read(link).catch(e => { console.error('probe', String(e)); return null; });
          if (found && !old) await this.ctx.storage.put(key, { at: Date.now(), found }).catch(() => {});
        }
        let head = '';
        if (found && kind === 'take-apart') { head = JSON.stringify({ probe: { files: found.files, kb: found.kb, signs: found.signs, scan: found.scan } }) + '\n'; await say(head); }
        const ask = again => fetch((this.env.API_BASE || 'https://api.anthropic.com') + '/v1/messages', {
          method: 'POST',
          signal: stop.signal,
          headers: { 'content-type': 'application/json', 'x-api-key': this.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
          body: JSON.stringify({
            model: this.env.MODEL,
            max_tokens: 16000,
            stream: true,
            output_config: { effort: this.env.EFFORT || 'medium' },
            tools: [
              { type: 'web_fetch_20250910', name: 'web_fetch', max_uses: found ? 2 : 3, max_content_tokens: found ? 5000 : 8000 },
              { type: 'web_search_20250305', name: 'web_search', max_uses: found && !again ? 1 : 5 },
            ],
            messages: [{ role: 'user', content: make(found ? { found: probeText(found), lines: numbered(found.scan) } : null, again) }],
          }),
        });
        let up = await ask();
        // A busy moment often passes, so it tries once more
        if (up.status === 429 || up.status === 529) { console.error('Claude API', up.status, (await up.text()).slice(0, 300)); await new Promise(r => setTimeout(r, 6000)); up = await ask(); }
        if (!up.ok) {
          const said = await up.text();
          console.error('Claude API', up.status, said.slice(0, 500));
          await refund();
          await say(JSON.stringify({ error: /credit balance/.test(said) ? 'paused' : up.status === 429 || up.status === 529 ? 'busy' : 'server' }) + '\n');
          return await out.close();
        }
        let all = await this.relay(up.body, say);
        // One empty answer is not the end. It looks again in other ways before it gives up.
        if (kind === 'take-apart' && !/"name"\s*:/.test(all)) {
          console.log('empty answer, looking again', all.slice(0, 200));
          await say('\n' + JSON.stringify({ search: 'other places that mention it' }) + '\n');
          const more = await ask(true);
          if (more.ok) all = await this.relay(more.body, say);
        }
        if (save && finished(head + all)) { await this.ctx.storage.put(save, { at: Date.now(), text: head + all }); await this.list(link, head + all); }
        await out.close();
      } catch (e) {
        stop.abort();
        console.error('stopped', String(e));
        // A failure on this side is not the visitor's fault. A visitor who presses Stop has no error here, and that run still counts, because it was paid for.
        if (e) await refund();
        await say('\n' + JSON.stringify({ error: e?.busy ? 'busy' : 'server' }) + '\n').then(() => out.close()).catch(() => out.abort(e).catch(() => {}));
      }
    })());
    return new Response(pipe.readable, { headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
  }

  // Turns Claude's event stream into plain text and returns all of it.
  async relay(stream, say) {
    const reader = stream.pipeThrough(new TextDecoderStream()).getReader();
    let rest = '', all = '', ended = false, looked = false, use = null, tool = null;
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      const rows = (rest + value).split('\n');
      rest = rows.pop();
      let add = '';
      for (const row of rows) {
        if (row.startsWith('data:') && row.includes('"text_delta"')) {
          // Text after a lookup starts on a new line, so a remark can't run into the first part.
          if (looked) { add += '\n'; looked = false; }
          add += JSON.parse(row.slice(5)).delta?.text || '';
        } else if (row.startsWith('data:') && row.includes('"content_block_start"') && row.includes('_tool_result"')) looked = true;
        else if (row.startsWith('data:') && row.includes('"content_block_start"') && row.includes('"server_tool_use"')) tool = '';
        else if (tool !== null && row.startsWith('data:') && row.includes('"input_json_delta"')) tool += JSON.parse(row.slice(5)).delta?.partial_json || '';
        else if (tool !== null && row.startsWith('data:') && row.includes('"content_block_stop"')) {
          // The visitor sees each page that is opened and each search, as it happens
          try { const t = JSON.parse(tool); await say('\n' + JSON.stringify(t.url ? { open: String(t.url).slice(0, 200) } : { search: String(t.query).slice(0, 120) }) + '\n'); } catch { /* no input */ }
          tool = null;
        }
        else if (row.startsWith('data:') && row.includes('"message_delta"')) use = JSON.parse(row.slice(5)).usage;
        else if (row.startsWith('event: message_stop')) ended = true;
        else if (row.startsWith('data:') && row.includes('"type":"error"')) throw Object.assign(new Error('Claude stopped early: ' + row.slice(5, 300)), { busy: /overloaded|rate_limit/.test(row) });
      }
      if (add) { all += add; await say(add); }
    }
    if (use) console.log('usage', JSON.stringify(use));
    if (!ended) throw new Error('The answer was cut off');
    return all;
  }

  // The address is hashed with the date, so visitors can't be recognized from one day to the next.
  async visitor(ip) {
    const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip + new Date().toISOString().slice(0, 10)));
    return [...new Uint8Array(h).slice(0, 8)].map(b => b.toString(16).padStart(2, '0')).join('');
  }

  // Adds a finished project to the public list, or counts one more visitor who opened it
  async list(link, t, who) {
    const list = await this.ctx.storage.get('recent') || [], key = cacheKey(link), old = list.find(x => cacheKey(x.link) === key);
    if (old) {
      this.seen ??= new Set();
      if (!who || this.seen.has(who + key)) return;
      this.seen.add(who + key);
      old.opens++;
    } else {
      const x = listing(link, t);
      if (!x) return;
      list.unshift(x);
    }
    await this.ctx.storage.put('recent', list.slice(0, 60));
  }

  async count(who, n) {
    const day = new Date().toISOString().slice(0, 10);
    let d = await this.ctx.storage.get('today');
    if (d?.day !== day) d = { day, total: 0, who: {} };
    if (n > 0 && d.total >= Number(this.env.DAILY_LIMIT)) return 'daily_limit';
    if (n > 0 && (d.who[who] || 0) >= Number(this.env.VISITOR_LIMIT)) return 'visitor_limit';
    d.total = Math.max(0, d.total + n);
    d.who[who] = Math.max(0, (d.who[who] || 0) + n);
    await this.ctx.storage.put('today', d);
    return '';
  }
}
