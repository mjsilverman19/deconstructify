"""For each part of the built-in projects: the specialist's name for it, and what fails when it is taken out.
Also the links to the sources, and the related method shown on the Technical setting."""

# name: (specialist name, what fails without it)
PARTS = {
    # Hinge
    'Collects your profile': ('Profile and preference features', 'New people have no history, so there’s nothing to rank them on.'),
    'Marks your dealbreakers': ('Hard constraints', 'Every preference becomes a maybe.'),
    'Rules people out': ('Reciprocal candidate filter', 'The feed fills with people who can never match.'),
    'Learns your taste': ('Implicit feedback', 'Everyone gets the same feed, however they swipe.'),
    'Adjusts after every like': ('Online preference updates', 'It keeps recommending your taste from last month.'),
    'Finds shared patterns': ('Collaborative filtering', 'It can learn only from your own likes, which are few.'),
    'Predicts a mutual like': ('Two-sided compatibility model', 'It shows people you’d like who won’t like you back.'),
    'Scores both directions': ('Reciprocal score', 'One-sided interest looks as good as a match.'),
    'Orders your feed': ('Discover ranking', 'The best candidate could sit at position 400.'),
    'Pairs you once a day': ('Gale–Shapley matching', 'Popular people collect every recommendation.'),
    'Makes offers in order': ('Proposal round', 'Nobody asks, so nobody gets paired.'),
    'Swaps for a better offer': ('Deferred acceptance', 'First come, first served. Pairs stop being stable.'),
    'Puts everyone in one pool': ('Stable roommates variant', 'It works only for two separate groups.'),
    'Asks how the date went': ('Offline outcome label', 'It optimizes for matches, not for dates that went well.'),
    # Shazam
    'Draws the sound': ('Spectrogram', 'Raw audio never lines up twice. There’s nothing stable to compare.'),
    'Keeps only the loudest dots': ('Constellation map of peaks', 'Voices and hiss go into the index. A noisy bar breaks it.'),
    'Survives a noisy bar': ('Peak survival under noise', 'One lost peak would lose the song.'),
    'Links dots into codes': ('Combinatorial hashing', 'Single peaks match millions of places. Search slows about 10,000 times.'),
    'Trades space for speed': ('Fan-out of 10', 'Too few pairs survive, or too many to store.'),
    'Looks up every code': ('Inverted index lookup', 'It has to compare your clip with every song, one at a time.'),
    'Checks the timing lines up': ('Offset histogram', 'Any song that shares a few codes looks like a match.'),
    # ChatGPT
    'Practices on piles of text': ('Pretraining', 'The weights stay random. It prints noise.'),
    'Keeps habits, not copies': ('Parametric knowledge', 'It could only repeat text, not write any.'),
    'Takes lessons from people': ('RLHF', 'It continues your text. Ask a question and it may write more questions.'),
    'Chops up your message': ('Tokenization', 'Text never becomes numbers, so nothing can be computed.'),
    'Works out what matters': ('Causal self-attention', 'Every word stands alone. “It” refers to nothing.'),
    'Picks the next piece': ('Softmax and sampling', 'It has a score for every word and no way to say one.'),
    'Adds it and goes again': ('Autoregressive decoding', 'You get one token. Then silence.'),
    # Google Maps
    'Watches phones move': ('Live probe speeds', 'A crash from five minutes ago doesn’t exist.'),
    'Remembers a normal Tuesday': ('Historical speed profiles', 'It assumes the road at 5 p.m. looks like it does now.'),
    'Bundles roads together': ('Supersegments', 'It needs millions of separate models, one for each stretch.'),
    'Lets jams spread': ('Graph neural network', 'Each road is predicted alone. Spillback from side streets vanishes.'),
    'Fixes the worst guesses': ('Tail error reduction', 'Most trips look fine, and the bad ones stay bad.'),
    'Lines up possible routes': ('Candidate route search', 'It can time any route, but it has none to time.'),
    'Puts the fastest first': ('ETA ranking', 'You get a list of routes in no useful order.'),
    # Uber
    'Covers the city in hexagons': ('H3 spatial index', '“Who’s nearby?” means checking every car in the city.'),
    'Avoids squares': ('Uniform neighbor distance', 'Diagonal neighbors count as close when they’re 41% farther.'),
    'Counts riders and cars': ('Surge pricing', 'Demand spikes and nothing pulls more drivers in.'),
    'Predicts the pickup time': ('Residual ETA model', 'It sends the car that’s near on the map, across the river.'),
    'Waits a few seconds': ('Batching window', 'It takes the first car it sees. The next rider pays for it.'),
    'Pairs everyone at once': ('Bipartite assignment', 'In Uber’s example, total wait goes from 8 minutes to 11.'),
    # Netflix
    'Makes many versions': ('Bitrate ladder', 'One file for everyone. Slow connections can’t play it.'),
    'Treats a cartoon differently': ('Per-title encoding', 'A flat cartoon uses as much data as an explosion.'),
    'Guesses tomorrow’s hits': ('Popularity prediction', 'The boxes near you fill up with shows nobody opens.'),
    'Ships shows overnight': ('Off-peak fill', 'Copies travel at 8 p.m., when the network is full.'),
    'Hides boxes near you': ('ISP-embedded caches', 'Every stream crosses the backbone.'),
    'Splits the work': ('Control and data plane split', 'Your device has no idea which box has the file.'),
    'Changes quality as you watch': ('Adaptive bitrate', 'The first dip in your connection freezes the picture.'),
    # Diffusion
    'Buries the photo in noise': ('Forward process', 'There are no noisy examples, so there’s nothing to learn from.'),
    'Jumps to any step': ('Closed-form marginal', 'Each training example needs up to 1,000 steps of simulation.'),
    'Guesses the noise': ('ε-prediction objective', 'The network never learns which part is noise.'),
    'Looks at every scale': ('U-Net with attention', 'It fixes texture but loses the overall shape.'),
    'Tells it how noisy': ('Timestep embedding', 'It treats light grain and pure static the same way.'),
    'Walks back from static': ('Ancestral sampling', 'You have a perfect denoiser and only static on the screen.'),
    'Adds a little noise back': ('Stochastic term', 'Samples drift toward an average, and variety drops.'),
    # Roughly Here
    'Times servers': ('Adaptive RTT probing', 'No measurements. The whole globe stays possible.'),
    'Starts wide': ('Scout round', 'It can’t tell which continent to look at.'),
    'Picks the farthest next': ('Farthest-first traversal', 'Scouts bunch up and leave whole regions unmeasured.'),
    'Moves closer': ('Adaptive refinement', 'The answer stays the size of a country.'),
    'Keeps the fastest reply': ('Minimum RTT filter', 'Traffic delays look like distance.'),
    'Asks for no content': ('HTTP HEAD probe', 'Download time leaks into the measurement.'),
    'Avoids saved copies': ('Cache busting', 'A stored copy answers in 0 ms, and distance means nothing.'),
    'Checks the nearest again': ('Sequential re-probe', 'The closest servers, which matter most, stay noisy.'),
    'Turns time into distance': ('Speed-of-light bound', 'You have milliseconds and no map.'),
    'Halves the round trip': ('One-way delay', 'Every circle is twice too big.'),
    'Multiplies by the speed of light': ('205.2 km per ms', 'Time never becomes distance.'),
    'Adds a margin': ('Anchor uncertainty', 'A badly placed server rules out your real location.'),
    'Draws a ring': ('Feasible disc', 'There’s nothing to intersect.'),
    'Solves for the spot': ('Constrained likelihood fit', 'You get overlapping circles and no answer.'),
    'Rules places out': ('Feasibility test', 'Physically impossible places stay in play.'),
    'Tests a grid': ('Coarse 2° grid', 'The search gets stuck near its first guess.'),
    'Removes your lag': ('Joint offset and stretch fit', 'Slow Wi-Fi pushes you a thousand kilometers away.'),
    'Allows for detours': ('Route stretch factor', 'Bent cables look like distance.'),
    'Trusts late replies less': ('Asymmetric Cauchy IRLS', 'One congested server drags the pin.'),
    'Zooms in': ('Nested grid refinement', 'The answer is never finer than 2 degrees.'),
    'Prefers likely places': ('Land and night-light prior', 'Ties go to the middle of the ocean.'),
    'Follows the cables': ('Submarine cable routing', 'Overseas servers all look farther than they are.'),
    'Maps 293 cables': ('Cable graph', 'Signals seem to cross oceans anywhere.'),
    'Finds the shortest path': ('Dijkstra', 'It can’t tell how long the wet route is.'),
    'Draws the result': ('Likelihood shader', 'The answer exists, but you can’t see how sure it is.'),
    'Colors the likely area': ('68% contour', 'A guess looks like a fact.'),
    'Uses 3D when it can': ('WebGL with 2D fallback', 'Older devices get a blank page.'),
    # Berlin Wall
    'Collects the photos': ('Archive corpus', 'There’s no record to rebuild from.'),
    'Relies on overlap': ('Overlap assumption', 'Neighboring photos have nothing in common.'),
    'Finds the overlaps': ('Pairwise matching', '906 photos and no idea which ones touch.'),
    'Uses an AI model to match': ('Model-based correspondence', 'Someone compares hundreds of photos by eye.'),
    'Marks doubtful joins': ('Match confidence', 'Weak joins look as solid as strong ones.'),
    'Checks the seams': ('Independent geometric check', 'One false match bends the whole strip.'),
    'Uses panels as a ruler': ('Panel width as scale', 'You have a picture with no meters in it.'),
    'Redraws the graffiti': ('Synthetic re-rendering', 'The archive photos are in copyright, so the page is empty.'),
    'Places it in Berlin': ('Georeferencing', '131 strips float with no address.'),
    'Method not explained': ('Undocumented step', 'Nobody outside can check the placement.'),
}

# The start of an evidence note: the page behind it
REFS = {
    'Hinge, “How we connect daters”': 'https://hinge.co/how-we-connect-daters',
    'Shazam’s own paper': 'https://www.princeton.edu/~cuff/ele201/files/Wang03-shazam.pdf',
    'OpenAI Help Center': 'https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-foundation-models-are-developed',
    'Ouyang et al.': 'https://arxiv.org/abs/2203.02155',
    'Vaswani et al.': 'https://arxiv.org/abs/1706.03762',
    'DeepMind’s post': 'https://deepmind.google/blog/article/traffic-prediction-with-advanced-graph-neural-networks',
    'Uber Engineering, H3': 'https://www.uber.com/us/en/blog/h3/',
    'Uber’s page on matching': 'https://www.uber.com/au/en/marketplace/matching/',
    'Hu et al.': 'https://arxiv.org/abs/2206.02127',
    'Netflix Open Connect overview': 'https://openconnect.netflix.com/Open-Connect-Overview.pdf',
    'Netflix Tech Blog, per-title': 'https://medium.com/netflix-techblog/per-title-encode-optimization-7e99442b62a2',
    'Huang et al.': 'https://arxiv.org/abs/1401.2209',
    'Ho et al.': 'https://arxiv.org/abs/2006.11239',
    'docs/': 'https://github.com/GBerghoff/roughly-here',
    'src/': 'https://github.com/GBerghoff/roughly-here',
    'README.md': 'https://github.com/GBerghoff/roughly-here',
    'The maker’s write-up': 'https://mackgrenfell.com/berlin-wall',
}

# The related method on the Technical setting: (name, how it relates)
KIN = {
    'hinge': ('Stable marriage, Gale and Shapley 1962', 'Two-sided preferences, provisional offers, and no pair who would both rather switch.'),
    'shazam': ('Geometric hashing, Lamdan and Wolfson 1988', 'It indexes small groups of feature points, then lets them vote for one consistent alignment.'),
    'chatgpt': ('Shannon’s guessing game, 1951', 'He measured the entropy of English by having people predict the next letter.'),
    'google-maps': ('Numerical weather prediction', 'Local cells exchange state with their neighbors to roll the present forward.'),
    'uber': ('The Hungarian method, Kuhn 1955', 'It finds the cheapest complete set of pairs, not the cheapest single pair.'),
    'netflix': ('CPU cache prefetching', 'It predicts the next access and moves the data closer before the request.'),
    'diffusion': ('Score matching with Langevin dynamics, Song and Ermon 2019', 'It learns the gradient of the data density at many noise levels, then follows it with noise.'),
    'roughly-here': ('GPS receivers', 'They solve for position and clock bias together, from ranges to known points.'),
    'berlin-wall': ('Automatic panorama stitching, Brown and Lowe 2007', 'It matches image pairs and takes connected components of the match graph as panoramas.'),
}


def finish(own):
    from detail import DETAIL, THESIS
    def walk(ps):
        for p in ps:
            p['term'], p['cut'] = PARTS[p['name']]
            if p['name'] in DETAIL:
                p['tech'], p['cut'] = DETAIL[p['name']]
            for start, url in REFS.items():
                if p.get('signal', '').startswith(start):
                    p['ref'] = url
            walk(p.get('parts', []))
    for key, project in own.items():
        walk(project['parts'])
        project['end']['thesis'] = THESIS[key]
        project['end']['kin'], project['end']['kinwhy'] = KIN[key]
    return own
