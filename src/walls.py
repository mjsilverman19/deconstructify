"""The lines that the opening scan reads, for the projects without a recorded scan.
They are formulas, constants, names and terms from each source. « » marks the pieces that light up during the animation."""

LINES = {
    # Shazam
    'Draws the sound': '«8 KHz», mono, 16 bit samples → «spectrogram»', 'Keeps only the loudest dots': '«spectrogram peaks» → «constellation map»',
    'Links dots into codes': 'Hash:time = [«f1»:«f2»:«Δt»]:t1', 'Looks up every code': '64-bit struct: «32 bits for the hash», «32 bits for the time offset and track ID»',
    'Checks the timing lines up': "«tk'» = «tk» + «offset»",
    # Diffusion
    'Buries the photo in noise': 'q(«xₜ» | xₜ₋₁) = N(xₜ; «√(1 − βₜ) xₜ₋₁», «βₜ I»)', 'Jumps to any step': 'xₜ = «√ᾱₜ x₀» + «√(1 − ᾱₜ) ε»',
    'Guesses the noise': '‖ «ε» − «ε_θ(√ᾱₜ x₀ + √(1 − ᾱₜ) ε, t)» ‖²', 'Looks at every scale': '«U-Net», self-attention at the «16 × 16» feature map resolution',
    'Walks back from static': 'xₜ₋₁ = 1/√αₜ («xₜ» − (1 − αₜ)/√(1 − ᾱₜ) «ε_θ(xₜ, t)») + «σₜ z»',
    # ChatGPT
    'Practices on piles of text': '«pretraining»: predict the «next token»', 'Takes lessons from people': 'loss(θ) = −log(σ(«r_θ(x, y_w)» − «r_θ(x, y_l)»))',
    'Chops up your message': '«byte-pair encoding»', 'Works out what matters': 'Attention(Q, K, V) = «softmax»(«QKᵀ»/√d_k)«V»',
    'Picks the next piece': 'p_i = «exp(z_i)» / «Σ exp(z_j)»', 'Adds it and goes again': 'consuming the «previously generated symbols»',
    # Google Maps
    'Watches phones move': '«live traffic» conditions', 'Remembers a normal Tuesday': '«historical traffic patterns»', 'Bundles roads together': '«Supersegments»',
    'Lets jams spread': '«Graph Neural Network»', 'Lines up possible routes': 'routing system → «candidate routes»', 'Puts the fastest first': '«ETA»',
    # Uber
    'Covers the city in hexagons': '«H3 index», «64-bit integer»', 'Counts riders and cars': '«surge pricing» on hexagons',
    'Predicts the pickup time': '«ETA» = «routing engine ETA» + «predicted residual»', 'Waits a few seconds': '«batched matching»', 'Pairs everyone at once': '«2 + 9» = 11 minutes, «4 + 4» = 8 minutes',
    # Netflix
    'Makes many versions': '«bitrate-resolution pairs», «convex hull»', 'Guesses tomorrow’s hits': '«popularity» prediction', 'Ships shows overnight': '«fill window»',
    'Hides boxes near you': '«Open Connect Appliance» (OCA)', 'Splits the work': '«AWS» control plane, «Open Connect» data plane', 'Changes quality as you watch': 'rate map «f(B)», buffer occupancy «B(t)»',
    # Roughly Here
    'Times servers': "method: «'HEAD'», mode: 'no-cors', cache: «'no-store'»", 'Starts wide': 'export const «SCOUTS» = 18;',
    'Picks the farthest next': 'gap[i] = «Math.min»(gap[i], «haversineKm(pool[i], pool[best])»);', 'Moves closer': 'export const «NEAR_ROUNDS» = [«24», «14»];',
    'Keeps the fastest reply': 'const «SAMPLES» = 4;', 'Asks for no content': "method: «'HEAD'»,", 'Avoids saved copies': "return url + (url.includes('?') ? '&' : '?') + 'r=' + «Math.random()».toString(36).slice(2);",
    'Checks the nearest again': 'for (let i = 0; i < «REFINE_SAMPLES» && !cancelled; i++) {', 'Turns time into distance': 'd(p, aᵢ) ≤ min(πR, «tᵢ/2» · «v_max» + «uᵢ»)',
    'Multiplies by the speed of light': 'v_max = «205.2 km/ms»', 'Solves for the spot': 'J(o, k) = Σ wᵢ («tᵢ» − «o» − «k τᵢ»)² + λ (k − k₀)²',
    'Follows the cables': 'const «LAND_COST_MULT» = 1.22;', 'Finds the shortest path': 'function «routesFrom»(origin: LatLon, targets: LatLon[]): (Route | null)[] {', 'Draws the result': 'ℓ_cut = «ℓ_peak» + «φ ln(1 − 0.6827)»',
    'Trusts late replies less': 'τᵢ = 1 / (1 + «lateᵢ²»)  if  lateᵢ > 0', 'Prefers likely places': 'Π(p) = 1.0 · «land(p)» + 1.5 · «b(p)»', 'Zooms in': '«5 nested» 13 × 13 local refinements',
    # Berlin Wall
    'Collects the photos': '«1,165» photos found, «906» used', 'Finds the overlaps': '906 photos → «131 strips», «5.30 km»', 'Checks the seams': 'panel width «1.2 m»',
    'Redraws the graffiti': 'photos in copyright → «redrawn lettering»', 'Places it in Berlin': 'placed to within «4 m»',
}

W = lambda f, *l: (f, l)
WALLS = {
    'shazam': [W('From Shazam’s own paper, 2003', 'noise resistant', 'translation invariant', 'Draws the sound', 'time-frequency graph', 'Keeps only the loudest dots', 'density criterion', 'anchor points', 'target zone', 'fan-out factor F = 10',
                 'Links dots into codes', '32-bit unsigned integer', 'p·[1 − (1 − p)^F]', 'Looks up every code', 'sorted by hash token value', 'Checks the timing lines up', "δtk = tk' − tk", 'histogram of δtk', 'false positive rate', 'GSM compression', '15 dB SNR')],
    'diffusion': [W('From the paper by Ho et al., 2020', 'p_θ(x₀) := ∫ p_θ(x₀:T) dx₁:T', 'Buries the photo in noise', 'αₜ := 1 − βₜ', 'ᾱₜ := ∏ αₛ', 'T = 1000', 'β₁ = 10⁻⁴', 'β_T = 0.02', 'p_θ(xₜ₋₁ | xₜ) = N(xₜ₋₁; μ_θ(xₜ, t), Σ_θ(xₜ, t))', 'Guesses the noise',
                     't ∼ Uniform({1, …, T})', 'ε ∼ N(0, I)'), W('Appendix B', 'Looks at every scale', 'sinusoidal position embedding', 'group normalization', 'EMA 0.9999'), W('Algorithm 2, sampling', 'x_T ∼ N(0, I)', 'for t = T, …, 1 do', 'Walks back from static', 'return x₀')],
    'chatgpt': [W('From OpenAI’s own description', 'parameters', 'Practices on piles of text'), W('From the InstructGPT paper, 2022', 'supervised fine-tuning (SFT)', 'reward model (RM)', 'Takes lessons from people', 'proximal policy optimization (PPO)', '1.3B', '175B'),
                W('From the transformer paper, 2017', 'Chops up your message', 'd_model = 512', 'N = 6', 'h = 8', 'PE(pos, 2i) = sin(pos / 10000^(2i/d_model))', 'Works out what matters', 'MultiHead(Q, K, V) = Concat(head₁, …, head_h) W^O', 'FFN(x) = max(0, xW₁ + b₁) W₂ + b₂', 'masked multi-head attention'),
                W('Standard methods', 'Picks the next piece', 'Adds it and goes again')],
    'google-maps': [W('From DeepMind’s post, 2020', 'Watches phones move', 'over 97% of trips', 'Remembers a normal Tuesday', 'rush hour', 'Bundles roads together', 'fully connected neural network', 'millions of models', 'Lets jams spread', 'message passing', 'nodes and edges', 'MetaGradients', 'learning rate schedule',
                      'Lines up possible routes', 'Puts the fastest first')],
    'uber': [W('From Uber’s post on H3, 2018', 'Covers the city in hexagons', 'icosahedron', '122 base cells', 'sixteen resolutions', 'kRing', 'Counts riders and cars'), W('From the DeeprETA paper, 2022', 'Predicts the pickup time', 'post-processing', 'linear transformer', 'quantile bucketizing', 'feature hashing', 'asymmetric Huber loss'),
             W('From Uber’s page on matching', 'Waits a few seconds', 'Pairs everyone at once')],
    'netflix': [W('From the Netflix Tech Blog, 2015', 'fixed bitrate ladder', '235 kbps, 320×240', '5800 kbps, 1920×1080', 'PSNR', 'Makes many versions'), W('From the Open Connect overview', 'Guesses tomorrow’s hits', 'Ships shows overnight', 'off-peak', 'Hides boxes near you', 'BGP', 'Splits the work', 'steering'),
                W('From Huang et al., 2014', 'reservoir', 'cushion', 'Changes quality as you watch', 'rebuffer rate')],
    'roughly-here': [W('src/probe/plan.ts', 'export const SCOUTS = 18;', 'export const NEAR_ROUNDS = [24, 14];', 'export const PER_PLACE = 2;', 'export const SAME_PLACE_KM = 60;', 'export function pickSpread(anchors: Anchor[], n: number)', 'const used = new Uint8Array(pool.length);'),
                     W('src/probe/index.ts', 'const SAMPLES = 4;', 'const CONCURRENCY = 6;', 'const t0 = performance.now();', 'Times servers', 'const wall = performance.now() - t0;', 'return { rttMs: entry.responseStart - entry.requestStart, tao: true };'),
                     W('docs/MATH.md', 'R = 6371 km', 'v_nom = 200 km/ms', 'Turns time into distance', 'k₀ = 1.45', 'Solves for the spot', 'σ_c = 150 km', 'ℓ(p) = −½ Σ ((d(p, aᵢ) − d̂ᵢ) / σᵢ)²', 'Draws the result'),
                     W('src/network/index.ts', 'const DEG = Math.PI / 180;', 'Follows the cables', 'const MAX_PLAUSIBLE_DETOUR = 1.95;', 'export function createNetwork(file: NetworkFile): Network {')],
    'berlin-wall': [W('From the maker’s write-up', 'June 1984', 'Bild 210, German Federal Archives', 'Collects the photos', 'GPT‑6.3 Astra', 'Finds the overlaps', 'doubtful joins', '2.95 km without them', 'Checks the seams', 'Rodalben', 'Redraws the graffiti', 'Places it in Berlin')],
}

SKETCH = 'The picture is a sketch of the idea.'


def scan(key, project):
    top = {p['name']: p for p in project['parts']}
    return [dict(f=f, l=[top[x]['line'] if x in top else x for x in l]) for f, l in WALLS[key]]


def mark(p):
    """Turns « » into the clean line and the list of pieces that light up."""
    m = LINES.get(p['name'])
    if m and 'line' not in p:
        p['line'] = m.replace('«', '').replace('»', '')
        p['lit'] = [x.split('»')[0] for x in m.split('«')[1:]]
