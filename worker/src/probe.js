// Reads what a browser downloads when it opens a page: the HTML, the response headers and the scripts
// that the page itself links to. It looks for signs of how the project works. It guesses no hidden addresses.
const MAX_FILE = 3_000_000, MAX_ALL = 7_000_000, MAX_SCRIPTS = 10, WAIT = 7000;

export const publicUrl = v => {
  try {
    const u = new URL(v);
    if (!/^https?:$/.test(u.protocol) || u.username || u.password || (u.port && !/^(80|443)$/.test(u.port))) return null;
    if (!/\.[a-z][a-z0-9-]+$/i.test(u.hostname) || /\.(local|internal|localhost|test|home|lan)$/i.test(u.hostname)) return null;
    return u;
  } catch { return null; }
};

async function get(url, max) {
  let u = publicUrl(url);
  for (let hop = 0; u && hop < 5; hop++) {
    const r = await fetch(u, { redirect: 'manual', signal: AbortSignal.timeout(WAIT), headers: { 'user-agent': 'Deconstructify/1.0 (+https://github.com/mjsilverman19/deconstructify)', accept: 'text/html,*/*' } });
    if (r.status >= 300 && r.status < 400 && r.headers.get('location')) { u = publicUrl(new URL(r.headers.get('location'), u).href); continue; }
    if (!r.ok || !r.body) return null;
    const reader = r.body.getReader(), d = new TextDecoder();
    let text = '', size = 0;
    while (size < max) { const { done, value } = await reader.read(); if (done) break; size += value.length; text += d.decode(value, { stream: true }); }
    reader.cancel().catch(() => {});
    return { url: u.href, headers: r.headers, text, size };
  }
  return null;
}

// [what to call it, how to spot it in the code]
const SIGNS = [
  ['WebSocket live connection', /new WebSocket\(|\bwss:\/\//], ['Server-sent events', /new EventSource\(|text\/event-stream/], ['Peer-to-peer video or data (WebRTC)', /RTCPeerConnection/],
  ['Encryption in the browser (Web Crypto)', /crypto\.subtle|subtle\.(encrypt|decrypt|deriveKey|importKey)/], ['Local database (IndexedDB)', /indexedDB\.open|["']indexedDB["']/], ['Works offline (service worker)', /serviceWorker\.register/],
  ['Background threads (Web Workers)', /new Worker\(/], ['WebAssembly', /WebAssembly\.(instantiate|compile)|\.wasm\b/], ['WebGL shaders', /gl_FragColor|gl_Position|#version 300 es/], ['WebGPU', /navigator\.gpu|@compute/],
  ['Audio engine (Web Audio)', /AudioContext/], ['Speech recognition', /SpeechRecognition/], ['Camera or microphone', /getUserMedia/], ['Location', /geolocation\.(getCurrentPosition|watchPosition)/], ['Motion sensors', /devicemotion|deviceorientation/],
  ['Conflict-free sync (CRDT)', /["'`\/]yjs["'`\/]|\bnew Y\.Doc\(|automerge|lamport ?(clock|timestamp)/], ['Spatial index', /\brbush\b|kdbush|geohash|quadtree/i], ['Shortest-path search', /dijkstra|a-?star\b/i], ['Force simulation', /forceSimulation|barnes.?hut/i],
  ['Fuzzy text search', /fuse\.js|levenshtein|minisearch|lunr\b/i], ['Vector similarity', /cosine_?similarity|text-embedding/i], ['Machine learning in the browser', /tensorflow|onnxruntime|transformers\.js|mediapipe/i], ['Seeded randomness', /mulberry32|seedrandom|simplex|perlin/i],
  ['Compression', /\bpako\b|lz-?string|new CompressionStream/i], ['GraphQL', /\bgql`|__typename|graphql/i], ['tRPC', /\btrpc\b/i], ['Predicts what you will open (prefetch)', /rel=["']?(prefetch|prerender)|speculationrules/i], ['A/B tests', /growthbook|launchdarkly|statsig|optimizely|split\.io/i],
  ['React', /react\.element|react-dom|__REACT/], ['Next.js', /__NEXT_DATA__|\/_next\//], ['Vue', /__VUE__|createElementVNode/], ['Nuxt', /__NUXT__|\/_nuxt\//], ['Svelte', /svelte-[a-z0-9]{5,}|__svelte/], ['Astro', /astro-island/], ['Angular', /ng-version/], ['Phoenix LiveView', /phx-socket|data-phx/], ['HTMX', /\bhx-(get|post)=/],
  ['Three.js', /THREE\.|WebGLRenderer/], ['D3', /d3-(selection|scale|force|geo)|\bd3\.v\d/], ['Mapbox or MapLibre', /mapbox-gl|maplibre/i], ['Leaflet', /leaflet/i], ['Lottie', /lottie/i], ['GSAP', /\bgsap\b/i], ['Matter.js physics', /Matter\.Engine/], ['Rapier or Cannon physics', /@dimforge\/rapier|cannon-es/i],
  ['Supabase', /supabase/i], ['Firebase', /firebaseio|firebaseapp|firestore/i], ['Convex', /convex\.(cloud|dev)/], ['Algolia search', /algolia/i], ['Stripe payments', /js\.stripe\.com/], ['Sentry error tracking', /sentry/i], ['PostHog analytics', /posthog/i], ['Segment analytics', /cdn\.segment|analytics\.js/], ['Google Analytics', /googletagmanager|gtag\(/],
  ['OpenAI', /api\.openai\.com|\bgpt-[345]/i], ['Claude', /api\.anthropic\.com|\bclaude-(opus|sonnet|haiku|fable)/i], ['Gemini', /generativelanguage\.googleapis|\bgemini-\d/i], ['Shopify', /cdn\.shopify\.com/], ['WordPress', /wp-content\//], ['Webflow', /assets\.website-files|data-wf-page/], ['Framer', /framerusercontent/],
];
// Words that often sit beside the logic that makes a project what it is
const LOGIC = /\b(similarity|relevance|ranking|rankScore|scoreFn|heuristic|weights?|threshold|decay|halfLife|smoothing|interpolate|debounce|throttle|optimistic|reconcil\w+|conflict|merge\w*|quantiz\w+|tolerance|epsilon|iterations|temperature|systemPrompt|system_prompt|retry\w*|backoff|staleTime|ttl|versionNonce|encrypt\w*|decrypt\w*|roomKey|embeddings?|signature|checksum|snapshot|rollback|hydrate|prefetch\w*|likelihood|softmax|latency|rtt\w*)\b\s*[:=(]/g;
const hide = s => s.replace(/(sk|pk|rk|ghp|gho|xox[a-z]|AIza|AKIA|eyJ)[-_A-Za-z0-9.]{12,}/g, '[hidden]').replace(/["'`][A-Za-z0-9+/_=-]{36,}["'`]/g, '"[hidden]"').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').replace(/\s+/g, ' ');
const host = v => { try { return new URL(v).hostname.replace(/^www\./, ''); } catch { return ''; } };
// Cuts one readable line out of packed code: from the statement's start to its end, at most 92 characters.
const cut = (t, i) => {
  const before = t.slice(Math.max(0, i - 44), i), stop = Math.max(...[';', '{', '}', '\n', ','].map(c => before.lastIndexOf(c)));
  const from = i - (stop >= 0 ? before.length - stop - 1 : Math.min(before.length, before.length - before.lastIndexOf(' ') - 1));
  let s = t.slice(from, from + 92).split('\n')[0];
  const end = Math.max(...[';', '}', ',', ')'].map(c => s.lastIndexOf(c)));
  if (s.length > 88 && end > 34) s = s.slice(0, end + 1);
  return hide(s).trim();
};
// The lines that the visitor watches being read: real pieces of each file, in the order they appear.
function readLines(files, page, h) {
  const out = [], used = new Set(), count = {};
  let total = 0;
  const heads = ['server', 'x-powered-by', 'via', 'x-vercel-cache', 'cf-cache-status'].filter(k => h.get(k)).map(k => k + ': ' + h.get(k).slice(0, 60));
  const parts = [...files.map(f => ({ name: f.url.split('?')[0].split('/').pop().slice(0, 48), size: f.size, text: f.text }))];
  const inline = [...page.matchAll(/<script\b(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)].map(m => m[1]).join('\n');
  if (inline.length > 200) parts.unshift({ name: 'the page itself', size: page.length, text: inline });
  if (heads.length) out.push({ f: 'What the server says', l: heads });
  for (const p of parts) {
    const hits = [];
    const add = (i, kind, cap) => { if (i < 0 || (count[kind] || 0) >= cap) return; const l = cut(p.text, i); if (l.length < 12 || used.has(l)) return; used.add(l); count[kind] = (count[kind] || 0) + 1; hits.push([i, l]); };
    for (const [n, re] of SIGNS) { const m = re.exec(p.text); if (m) add(m.index, n, 2); }
    for (const m of p.text.matchAll(LOGIC)) add(m.index, 'l' + m[1], 1);
    for (const m of p.text.matchAll(/["'`]\/(?:api|graphql|v\d|rpc|trpc|ws|socket|_api|search|events?)\b[\w/${}.:?=-]{2,70}["'`]/g)) add(m.index, 'path', 8);
    for (const m of p.text.matchAll(/\b[A-Z][A-Z0-9]+_[A-Z0-9_]{3,30}\s*[:=]\s*-?\d/g)) add(m.index, 'const', 8);
    for (const m of p.text.matchAll(/JSON\.stringify\(|Math\.(?:imul|exp|log|hypot|atan2)\(|requestAnimationFrame\(|localStorage\.setItem\(|\.sort\(\(/g)) add(m.index, 'x' + m[0], 2);
    if (!hits.length) continue;
    const l = hits.sort((a, b) => a[0] - b[0]).map(x => x[1]).slice(0, Math.max(4, 60 - total));
    if (total >= 60) break;
    total += l.length;
    out.push({ f: p.name + ', ' + (p.size > 1e6 ? (p.size / 1e6).toFixed(1) + ' MB' : Math.max(1, Math.round(p.size / 1024)) + ' KB'), l });
  }
  return out;
}

const top = (list, n) => [...new Set(list.filter(Boolean))].slice(0, n);

export async function probe(link) {
  const page = await get(link, 1_500_000).catch(() => null);
  if (!page) return null;
  const html = page.text, base = page.url, srcs = [];
  for (const m of html.matchAll(/<script\b[^>]*\bsrc=["']([^"']+)["']|<link\b[^>]*rel=["']modulepreload["'][^>]*href=["']([^"']+)["']|<link\b[^>]*href=["']([^"']+\.m?js[^"']*)["'][^>]*rel=["'](?:modulepreload|preload)["']/gi)) {
    try { srcs.push(new URL((m[1] || m[2] || m[3]).replace(/&amp;/g, '&'), base).href); } catch { /* not an address */ }
  }
  const site = host(base).split('.').slice(-2).join('.');
  const dull = /googletagmanager|google-analytics|gtag|facebook|hotjar|cookie|consent|recaptcha|polyfill|doubleclick/i;
  const order = top(srcs, 60).filter(s => !dull.test(s)).sort((a, b) => Number(host(b).endsWith(site)) - Number(host(a).endsWith(site)));
  const files = [];
  let all = page.size;
  const read = async list => { for (const f of await Promise.all(list.map(s => get(s, MAX_FILE).catch(() => null)))) if (f && all < MAX_ALL && !/^\s*</.test(f.text)) { files.push(f); all += f.size; } };
  await read(order.slice(0, MAX_SCRIPTS));
  // Many sites start with a small loader, so follow the files that the first scripts name
  if (files.length && files.length < MAX_SCRIPTS && all < 1_500_000) {
    const next = [];
    for (const f of files) for (const m of f.text.matchAll(/["'`]((?:\.{0,2}\/)?[\w./-]+-?[\w-]*\.m?js)["'`]/g)) { try { const u = new URL(m[1], m[1].startsWith('assets/') ? new URL('/', base) : f.url).href; if (host(u).endsWith(site) && !files.some(x => x.url === u) && !order.includes(u)) next.push(u); } catch { /* not an address */ } }
    await read(top(next, MAX_SCRIPTS - files.length));
  }
  const code = files.map(f => f.text).join('\n'), both = html + '\n' + code;
  const tags = (html.match(/<(?:script|link)\b[^>]*>|<script\b[^>]*>[\s\S]*?<\/script>/gi) || []).join('\n') + '\n' + code;
  const signs = SIGNS.filter(([, re]) => re.test(both)).map(([n]) => n);
  const nearby = [];
  for (const [n, re] of SIGNS.slice(0, 28)) { if (nearby.length >= 9) break; const m = re.exec(code); if (m) nearby.push(n + ': ' + hide(code.slice(Math.max(0, m.index - 120), m.index + 160))); }
  const logic = [], seen = new Set();
  for (const m of code.matchAll(LOGIC)) { if (logic.length >= 16) break; if (seen.has(m[1])) continue; seen.add(m[1]); logic.push(hide(code.slice(Math.max(0, m.index - 80), m.index + 130))); }
  const h = page.headers, pick = ['server', 'x-powered-by', 'x-vercel-cache', 'cf-cache-status', 'x-served-by', 'via', 'cache-control', 'cross-origin-opener-policy'];
  const text = html.replace(/<(script|style|svg)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  const data = {
    scan: readLines(files, html, page.headers), files: files.length + 1, kb: Math.round(all / 1024), signs,
    headers: Object.fromEntries(pick.filter(k => h.get(k)).map(k => [k, h.get(k).slice(0, 90)])),
    generator: html.match(/<meta[^>]+name=["']generator["'][^>]+content=["']([^"']+)/i)?.[1] || '',
    libraries: top([...code.matchAll(/\/\*!?\s*@?(?:license|preserve)?\s*\**\s*([\w@./ -]{2,40}? v?\d+\.\d+(?:\.\d+)?)/gi)].map(m => m[1].trim()), 20),
    endpoints: top([...both.matchAll(/["'`](\/(?:api|graphql|v\d|rpc|trpc|ws|socket|_api|search|events?)\b[\w/${}.:?=-]{0,70})["'`]/g)].map(m => hide(m[1])), 24),
    calls: top([...tags.matchAll(/(?:https?|wss):\/\/([a-z0-9-]+(?:\.[a-z0-9-]+)+)/gi)].map(m => m[1].toLowerCase()).filter(d => !/w3\.org|schema\.org|reactjs\.org|react\.dev|github\.com|mozilla|example\.|googletagmanager|facebook|twitter|x\.com|linkedin|instagram|fonts\./.test(d)), 24),
    repos: top([...((html.match(/github\.com\/[\w.-]+\/[\w.-]+/g) || []).length > 12 ? code : both).matchAll(/github\.com\/([\w.-]+\/[\w.-]+)/g)].map(m => 'https://github.com/' + m[1].replace(/\.git$/, '')).filter(r => !/facebook\/react|sponsors\//.test(r)), 6),
    models: top([...both.matchAll(/["'`]((?:gpt|claude|gemini|llama|mistral|whisper|text-embedding|dall-e|flux|stable-diffusion)-[\w.-]{1,30})["'`]/gi)].map(m => m[1]), 8),
    bigConstants: top([...code.matchAll(/\b([A-Z][A-Z0-9_]{5,30})\s*[:=]\s*(-?\d[\d_.e]*)/g)].map(m => m[1] + '=' + m[2]), 24),
    nearby, logic, words: hide(text.slice(0, 1500)),
  };
  return data;
}

// Trims the findings so that they stay cheap to send
export const probeText = p => {
  const o = { ...p };
  delete o.scan;
  for (const k of Object.keys(o)) if (o[k] === '' || (Array.isArray(o[k]) && !o[k].length)) delete o[k];
  return JSON.stringify(o).slice(0, 12000);
};

// Every line gets a number, so that a part can point at the exact line that shows it
export const numbered = scan => { let n = 0; return (scan || []).map(b => '# ' + b.f + '\n' + b.l.map(l => n++ + ': ' + l).join('\n')).join('\n'); };

const plain = s => s.replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;|&rsquo;/g, '’').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
const texOf = s => plain(s).replace(/\\(?:displaystyle|textstyle|left|right|bigl?|bigr?|Bigl?|Bigr?|,|;|!)(?![a-zA-Z])/g, '').replace(/\\(?:mathrm|mathbf|mathcal|text|operatorname|boldsymbol|bm|mathit|textbf)\s*\{([^{}]*)\}/g, '$1').replace(/_\{(\w)\}/g, '_$1').replace(/\^\{(\w)\}/g, '^$1').replace(/\s+/g, ' ').trim();

// A paper: its section names and its formulas, from the HTML version that arXiv makes
export async function probePaper(link) {
  const id = link.match(/arxiv\.org\/(?:abs|pdf|html)\/([\w.\-/]+?)(?:\.pdf)?(?:[?#]|$)/)?.[1];
  if (!id) return null;
  let d = null;
  for (const base of ['https://arxiv.org/html/', 'https://ar5iv.labs.arxiv.org/html/']) { d = await get(base + id, 2_500_000).catch(() => null); if (d && /alttext=/.test(d.text)) break; d = null; }
  if (!d) return null;
  const scan = [], seen = new Set();
  let block = null, n = 0, inBlock = 0;
  for (const m of d.text.matchAll(/<h[23]\b[^>]*>([\s\S]*?)<\/h[23]>|<math\b[^>]*alttext="([^"]+)"/g)) {
    if (n >= 60) break;
    if (m[1] != null) { const f = plain(m[1]).slice(0, 80); if (/^(references|acknowledg|abstract|report issue)/i.test(f) || f.length < 3) { block = null; if (/^references/i.test(f)) break; continue; } block = { f, l: [] }; inBlock = 0; scan.push(block); continue; }
    const t = texOf(m[2]);
    if (!block || inBlock >= 8 || t.length < 9 || t.length > 130 || seen.has(t) || !/[=\\]/.test(t)) continue;
    seen.add(t); block.l.push(t); n++; inBlock++;
  }
  const kept = scan.filter(b => b.l.length);
  return n < 4 ? null : { scan: kept, files: 1, kb: Math.round(d.size / 1024), signs: [] };
}

// A GitHub repository: its file list and the definitions in the files that look most like the core
export async function probeRepo(link) {
  const m = link.match(/^https:\/\/github\.com\/([\w.-]+)\/([\w.-]+)/);
  if (!m) return null;
  const repo = m[1] + '/' + m[2].replace(/\.git$/, ''), raw = f => 'https://raw.githubusercontent.com/' + repo + '/HEAD/' + f.split('/').map(encodeURIComponent).join('/');
  let paths = [];
  const tree = await get('https://api.github.com/repos/' + repo + '/git/trees/HEAD?recursive=1', 4_000_000).catch(() => null);
  if (tree) try { paths = JSON.parse(tree.text).tree.filter(x => x.type === 'blob').map(x => [x.path, x.size || 0]); } catch { /* too large or not JSON */ }
  // GitHub limits how often this can be asked, so a public mirror of the file list stands in
  for (const b of paths.length ? [] : ['main', 'master']) { const d = await get('https://data.jsdelivr.com/v1/packages/gh/' + repo + '@' + b + '?structure=flat', 4_000_000).catch(() => null); if (d) try { paths = JSON.parse(d.text).files.map(x => [x.name.slice(1), x.size || 0]); break; } catch { /* not a list */ } }
  if (!paths.length) { const p = await get(link, 1_500_000).catch(() => null); if (p) paths = top([...p.text.matchAll(/\/blob\/[^/"]+\/([\w./-]+)"/g)].map(x => x[1]), 60).map(x => [x, 1000]); }
  const good = paths.filter(([p, s]) => /\.(py|js|mjs|ts|tsx|jsx|go|rs|c|cc|cpp|h|java|kt|swift|rb|zig|ex|exs|jl|lua|glsl|wgsl)$/.test(p) && s < 400_000 && !/(^|\/)(tests?|__tests__|spec|examples?|docs?|vendor|node_modules|dist|build|third_party|benchmarks?|scripts?|\.github)\/|\.(test|spec|min|d)\.|(^|\/)(setup|conftest|__init__)\.py$|config\./i.test(p));
  const name = m[2].toLowerCase().replace(/[^a-z0-9]/g, '');
  const score = ([p, s]) => Math.min(s, 40000) / 10000 - p.split('/').length * .7 + (/core|engine|main|model|index|lib|algo|solver|train|parser|render|sync|crypto/i.test(p) ? 2 : 0) + (p.toLowerCase().replace(/[^a-z0-9]/g, '').includes(name) ? 1 : 0);
  const pick = good.sort((a, b) => score(b) - score(a)).slice(0, 6).map(x => x[0]);
  const files = (await Promise.all(pick.map(f => get(raw(f), 400_000).then(r => r && { f, r }).catch(() => null)))).filter(Boolean);
  const scan = [], per = files.length > 3 ? 12 : 20;
  let size = 0;
  for (const { f, r } of files) {
    size += r.size;
    // Lines that compute something tell more than names, so they come first. The page shows them in file order.
    const l = [], seen = new Set();
    r.text.split('\n').forEach((row, i) => {
      const t = row.trim();
      if (t.length < 12 || t.length > 130 || seen.has(t) || /^(#(?!define)|\/\/|\*|\/\*|import |from |print|console\.|assert|raise|throw )/.test(t)) return;
      seen.add(t);
      const s = (/\b(softmax|cross_entropy|sqrt|exp|log|topk|multinomial|backward|grad\w*|hash\w*|encrypt|decrypt|sort\w*|merge\w*|heap\w*|score\w*|weights?|loss|attn?|attention|transpose|matmul|einsum|quantiz\w*|sample|decay|momentum|threshold|lock|mutex|atomic|queue|cache\w*|diff|patch|parse|token\w*|split|nearest|distance|cos|sin|dot|norm\w*|mask\w*|retry|snapshot|commit)\b/i.test(t) ? 3 : 0) + (/[*@/%^]|<<|>>|\*\*/.test(t) ? 1.5 : 0) + (/=(?!=)/.test(t) ? .5 : 0) + (/^(export |pub |async |static )*(def|class|func|fn|function|struct|impl)\b/.test(t) ? 1.6 : 0) + (/^[A-Z][A-Z0-9_]{3,}\s*[:=]/.test(t) ? 2.5 : 0);
      if (s >= 1.6) l.push([i, s, hide(t).slice(0, 110)]);
    });
    const some = l.sort((a, b) => b[1] - a[1] || a[0] - b[0]).slice(0, per).sort((a, b) => a[0] - b[0]).map(x => x[2]);
    if (some.length) scan.push({ f, l: some });
  }
  return scan.length ? { scan, files: files.length, kb: Math.max(1, Math.round(size / 1024)), signs: [], tree: paths.slice(0, 80).map(x => x[0]) } : null;
}
