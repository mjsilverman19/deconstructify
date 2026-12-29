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
const LOGIC = /\b(similarity|relevance|ranking|rankScore|scoreFn|heuristic|weights?|threshold|decay|halfLife|smoothing|interpolate|debounce|throttle|optimistic|reconcil\w+|conflict|merge\w*|quantiz\w+|tolerance|epsilon|iterations|temperature|systemPrompt|system_prompt|retry\w*|backoff|staleTime|ttl)\b\s*[:=(]/g;
const hide = s => s.replace(/(sk|pk|rk|ghp|gho|xox[a-z]|AIza|AKIA|eyJ)[-_A-Za-z0-9.]{12,}/g, '[hidden]').replace(/["'`][A-Za-z0-9+/_=-]{36,}["'`]/g, '"[hidden]"').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').replace(/\s+/g, ' ');
const host = v => { try { return new URL(v).hostname.replace(/^www\./, ''); } catch { return ''; } };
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
    files: files.length + 1, kb: Math.round(all / 1024), signs,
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
  for (const k of Object.keys(o)) if (o[k] === '' || (Array.isArray(o[k]) && !o[k].length)) delete o[k];
  return JSON.stringify(o).slice(0, 12000);
};
