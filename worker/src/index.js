// Takes new links apart for the public site. It keeps the API key private, limits daily use,
// and saves each finished breakdown so the next visitor gets it at once.
import { DurableObject } from 'cloudflare:workers';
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
  try {
    const u = new URL(text(v, 250));
    if (!/^https?:$/.test(u.protocol) || u.username || u.password || !u.hostname.includes('.')) return null;
    u.hash = '';
    return u.href;
  } catch {
    return null;
  }
}
const cacheKey = link => {
  const u = new URL(link);
  return 'page:' + u.hostname.replace(/^www\./, '') + u.pathname.replace(/\/+$/, '') + u.search;
};
// A breakdown is worth saving when it has a title and at least three parts.
const finished = t => {
  const rows = t.split('\n').filter(l => { try { return l.trim()[0] === '{' && JSON.parse(l); } catch { return false; } });
  return rows.length >= 4 && rows.some(l => JSON.parse(l).title);
};

// One object handles every request, so the daily count is exact.
export class Gate extends DurableObject {
  async fetch(req) {
    const kind = new URL(req.url).pathname.slice(1);
    const raw = await req.text();
    if (raw.length > 12000) return fail('bad_request', 400);
    let body;
    try { body = JSON.parse(raw); } catch { return fail('bad_request', 400); }

    let prompt, save = '';
    if (kind === 'take-apart') {
      const link = cleanLink(body?.link), about = text(body?.about, 1500);
      if (link === null || (!link && !about)) return fail('bad_request', 400);
      if (link && !about) {
        save = cacheKey(link);
        const hit = await this.ctx.storage.get(save);
        if (hit && Date.now() - hit.at < KEEP) return new Response(hit.text, { headers: { 'content-type': 'text/plain; charset=utf-8', 'x-saved': '1' } });
      }
      prompt = takeApartPrompt({ link, about, mode: 'open' });
    } else {
      const d = { title: text(body?.title, 80), url: cleanLink(body?.url) || '', what: text(body?.what, 300), trail: text(body?.trail, 400), how: text(body?.how, 600), listed: text(body?.listed, 3000) };
      if (!d.title || !d.trail) return fail('bad_request', 400);
      prompt = deeperPrompt({ ...d, mode: 'open' });
    }
    if (!this.env.ANTHROPIC_API_KEY) return fail('server', 503);

    const who = await this.visitor(req.headers.get('cf-connecting-ip') || 'unknown');
    const refused = await this.count(who, 1);
    if (refused) return fail(refused, 429);

    const stop = new AbortController();
    let up;
    try {
      up = await fetch((this.env.API_BASE || 'https://api.anthropic.com') + '/v1/messages', {
        method: 'POST',
        signal: stop.signal,
        headers: { 'content-type': 'application/json', 'x-api-key': this.env.ANTHROPIC_API_KEY, 'anthropic-version': '2023-06-01' },
        body: JSON.stringify({
          model: this.env.MODEL,
          max_tokens: 12000,
          stream: true,
          output_config: { effort: 'low' },
          tools: [
            { type: 'web_fetch_20250910', name: 'web_fetch', max_uses: 3, max_content_tokens: 10000 },
            { type: 'web_search_20250305', name: 'web_search', max_uses: 2 },
          ],
          messages: [{ role: 'user', content: prompt }],
        }),
      });
    } catch {
      await this.count(who, -1);
      return fail('server', 502);
    }
    if (!up.ok) {
      console.error('Claude API', up.status, (await up.text()).slice(0, 500));
      await this.count(who, -1);
      return up.status === 429 || up.status === 529 ? fail('busy', 503) : fail('server', 502);
    }
    return new Response(this.relay(up.body, stop, save), { headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'no-store' } });
  }

  // Turns Claude's event stream into plain text, and saves the finished result.
  relay(stream, stop, save) {
    const reader = stream.pipeThrough(new TextDecoderStream()).getReader(), enc = new TextEncoder();
    let rest = '', all = '', ended = false, looked = false;
    return new ReadableStream({
      pull: async out => {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) {
            if (!ended) return out.error(new Error('The answer was cut off'));
            if (save && finished(all)) await this.ctx.storage.put(save, { at: Date.now(), text: all });
            return out.close();
          }
          const rows = (rest + value).split('\n');
          rest = rows.pop();
          let add = '';
          for (const row of rows) {
            if (row.startsWith('data:') && row.includes('"text_delta"')) {
              // Text after a lookup starts on a new line, so a remark can't run into the first part.
              if (looked) { add += '\n'; looked = false; }
              add += JSON.parse(row.slice(5)).delta?.text || '';
            } else if (row.startsWith('data:') && row.includes('"content_block_start"') && row.includes('_tool_result"')) looked = true;
            else if (row.startsWith('event: message_stop')) ended = true;
            else if (row.startsWith('event: error')) return out.error(new Error('Claude stopped early'));
          }
          if (add) { all += add; return out.enqueue(enc.encode(add)); }
        }
      },
      cancel: () => stop.abort(),
    });
  }

  // The address is hashed with the date, so visitors can't be recognized from one day to the next.
  async visitor(ip) {
    const h = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip + new Date().toISOString().slice(0, 10)));
    return [...new Uint8Array(h).slice(0, 8)].map(b => b.toString(16).padStart(2, '0')).join('');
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
