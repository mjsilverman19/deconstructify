"""Projects everyone knows, taken apart from what their makers published."""
from hinge import S


def P(title, url, what, easy, tech, model, parts, end):
    keys = ('trick', 'easy', 'how', 'tech', 'also', 'why')
    return dict(v=4, title=title, url=url, what=what, easy=easy, tech=tech, model=model, parts=parts, end=dict(zip(keys, end)))


SKETCH = 'The animations are sketches of each idea, so their numbers are made up. '
W = 'Shazam’s own paper, Wang 2003'
SHAZAM = P('Shazam', 'https://www.shazam.com/',
    'It turns a song into a pattern of loud points, then finds the one track with the same pattern.',
    'It turns a song into a map of dots, and finds the song with the same dots.',
    'It hashes pairs of spectrogram peaks and confirms a match by a consistent time offset.',
    SKETCH + 'This is the method that Shazam published in 2003. It may have changed since.',
    [
        S('Draws the sound', 'It turns the sound into a picture. Low notes sit at the bottom, high notes at the top, and time runs across.',
          'It splits the recording into short moments and measures how strong each pitch is in each one.',
          'A spectrogram gives energy by time and frequency. The paper’s tests used 8 kHz, mono, 16-bit audio.',
          ('wave', 'song', 'dot', 'sounds'), W),
        S('Keeps only the loudest dots', 'It keeps the points that stand out and throws the rest away. Now the song looks like stars in a night sky.',
          'It keeps a point only if it’s stronger than everything around it. Chatter and traffic rarely hide those points.',
          'Local spectrogram maxima form a “constellation map”. A density rule spreads them evenly, and the amplitudes are discarded.',
          ('filter', 'dot', 'star', 'points'), W, parts=[
              S('Survives a noisy bar', 'Even if noise hides nearly all the dots, a few good ones are enough.',
                'A 15-second clip can still match when only 1 to 2% of its codes survive.',
                'In a test on 10,000 tracks, 15 s samples reached 50% recognition at about −9 dB signal-to-noise.',
                ('scan', 'dot', 'star', 'dots'), W)]),
        S('Links dots into codes', 'It joins each dot to a few of its neighbors. Each pair becomes a short number, like a tiny barcode.',
          'Each pair of points becomes one number: the first pitch, the second pitch and the time between them.',
          'Each anchor pairs with about 10 peaks in a target zone. Two frequencies and a time difference pack into a 32-bit hash.',
          ('network', 'dot', 'star', 'dots'), W, eq='code = pitch 1 + pitch 2 + time gap', parts=[
              S('Trades space for speed', 'Pairs take more room to store, but they make the search thousands of times faster.',
                'A single point looks like millions of others. A pair is far rarer, so there’s much less to check.',
                'With a fan-out of 10, search is about 10,000 times faster for 10 times the storage.',
                ('compare', 'dot', 'star', 'pairs'), W)]),
        S('Looks up every code', 'It has a huge list of codes from songs it already knows. It checks which songs share yours.',
          'It doesn’t play through songs. It jumps straight to each code in a sorted list, and finds the songs that contain it.',
          'Entries are 64-bit records sorted by hash: 32 bits of hash, 32 bits of time offset and track ID.',
          ('store', 'song', 'star', 'codes'), W),
        S('Checks the timing lines up', 'Lots of songs share a few codes. Only the right one has them in the same order, with the same gaps.',
          'For each candidate, it subtracts the clip’s time from the song’s time for every shared code. In the true match, the answers agree.',
          'It builds a histogram of time differences per track. The height of its peak is the score, tested against a false-positive threshold.',
          ('chance', 'song', 'star', 'codes'), W, eq='offset = time in song − time in clip'),
    ],
    ('A few bright points are enough', 'You don’t need the whole song to know it. A few dots that stand out, in the right places, can only be one song.',
     'The strongest points survive noise. Pairing them makes them rare, and matching times prove they come from one recording.',
     'Sparse, robust features plus combinatorial hashing make lookup cheap. Temporal alignment then rejects accidental collisions.',
     'Spotting the Big Dipper', 'You know it from seven bright stars, even on a hazy night.'))

OH = 'OpenAI Help Center, how its models are developed'
RL = 'Ouyang et al. 2022, the InstructGPT paper'
GP = 'Vaswani et al. 2017, the transformer paper'
CHATGPT = P('ChatGPT', 'https://chatgpt.com/',
    'It writes by predicting the next small piece of text, again and again.',
    'It writes an answer one small piece at a time, by guessing what comes next.',
    'It’s a large transformer, pretrained on next-token prediction, tuned with human feedback and sampled one token at a time.',
    SKETCH + 'OpenAI doesn’t publish the full design of its current models.',
    [
        S('Practices on piles of text', 'It reads a mountain of writing and keeps guessing the next word. Each wrong guess makes it a little better.',
          'It guesses the next word in real text, checks the answer and nudges its internal numbers. Then it repeats this at enormous scale.',
          'Pretraining minimizes next-token cross-entropy by gradient descent. What it learns lives in the weights.',
          ('learn', 'word', 'star', 'guesses'), OH, parts=[
              S('Keeps habits, not copies', 'It doesn’t keep the pages it read. It keeps what it learned from them, like you do after a book.',
                'What’s left after practice is a very large set of numbers that captures patterns in language.',
                'OpenAI says its models don’t store copies of training data. Parameters shift slightly to reflect patterns.',
                ('transform', 'doc', 'dot', 'pages'), OH)]),
        S('Takes lessons from people', 'People wrote good answers for it to copy. Then they picked the better of two answers, over and over.',
          'People ranked its answers. A second system learned those preferences and scored new answers, which taught it to be more helpful.',
          'Supervised fine-tuning, then a reward model trained on rankings of 4 to 9 outputs, then PPO against it. Labelers preferred the 1.3B result to 175B GPT-3.',
          ('compare', 'message', 'heart', 'answers'), RL),
        S('Chops up your message', 'It cuts your words into small chunks. A long word may become two or three pieces.',
          'Your message is split into tokens, which are words, parts of words or punctuation marks. Each one becomes a number.',
          'Text maps to token IDs from a fixed vocabulary. In English, a token averages about four characters.',
          ('split', 'message', 'word', 'chunks'), OH),
        S('Works out what matters', 'In “the dog chased its tail”, it has to work out that “its” means the dog. It does that for every word.',
          'Each word looks at the words before it and takes in more from the ones that matter. That happens layer after layer.',
          'Stacked masked self-attention. Weights come from query and key similarity. Dividing by √d stops large dot products from saturating the softmax.',
          ('network', 'word', 'star', 'words'), GP, eq='attention = softmax(QKᵀ ÷ √d) V'),
        S('Picks the next piece', 'It gives every possible next word a score. A likely word usually wins, but not always.',
          'It turns scores into chances and picks one, with a bit of luck. That’s why the same question can get different answers.',
          'A softmax over the vocabulary gives a probability per token, and a sampling step draws one.',
          ('predict', 'word', 'star', 'words'), OH, eq='chance = e^score ÷ sum of every e^score'),
        S('Adds it and goes again', 'It puts that piece on the end, reads everything again and guesses the next one. That’s why the words appear bit by bit.',
          'Each new piece joins the text and shapes the next guess, until it picks a special “I’m done” piece.',
          'Decoding is autoregressive: output tokens join the context until a stop token or a length limit.',
          ('loop', 'word', 'message', 'pieces'), GP),
    ],
    ('Guess the next word, well enough', 'To guess the next word really well, you have to pick up a lot about the world. Do it over and over, and you get an answer.',
     'One simple task, repeated at huge scale, teaches grammar, facts and style. The same task, looped, writes the reply.',
     'Next-token prediction serves as both the training objective and the generation procedure. Human feedback shifts which continuations it prefers.',
     'Your phone’s keyboard', 'It suggests the next word as you text. This is that idea, made enormous.'))

DM = 'DeepMind’s post on Google Maps, 2020'
MAPS = P('Google Maps', 'https://www.google.com/maps',
    'It predicts what traffic will be like when you get there, then ranks routes by arrival time.',
    'It guesses how busy each road will be by the time you reach it.',
    'It ranks candidate routes by ETA, using a graph neural network over groups of connected road segments.',
    SKETCH + 'Google hasn’t published how it finds its candidate routes.',
    [
        S('Watches phones move', 'Lots of phones on a road, all moving slowly, means a traffic jam.',
          'It combines anonymous movement data from many phones into a live speed for each stretch of road.',
          'Anonymized, aggregated travel data gives real-time speeds per road segment, worldwide.',
          ('map', 'phone', 'pin', 'phones'), DM),
        S('Remembers a normal Tuesday', 'It knows how that road usually behaves at this time, so it can guess what happens next.',
          'Live speed shows only this moment. Past patterns show what usually happens 10, 20 or 50 minutes from now.',
          'Live conditions are combined with historical traffic patterns, because the current state alone can’t predict later parts of a drive.',
          ('schedule', 'car', 'clock', 'drives'), DM),
        S('Bundles roads together', 'Roads affect each other, so it looks at a whole stretch at once, not one block at a time.',
          'It groups neighboring pieces of road that share a lot of traffic into longer stretches, and predicts each stretch as a unit.',
          'A route analyzer processes terabytes of traffic data to build “Supersegments”: adjacent segments that share significant volume.',
          ('merge', 'car', 'cube', 'roads'), DM),
        S('Lets jams spread', 'A jam on a small street can spill onto the big road beside it. It learns how that spreads.',
          'Each piece of road passes information to the pieces it touches, so the forecast accounts for side streets, turns and merges.',
          'A graph neural network treats segments as nodes and connections as edges. Message passing updates both.',
          ('network', 'car', 'bolt', 'roads'), DM, parts=[
              S('Fixes the worst guesses', 'It was already right most of the time. This made it wrong far less often.',
                'Its predictions were already accurate for over 97% of trips. The new method cut the remaining misses, by up to about half in some cities.',
                'Reported ETA improvements ranged from 16% in London to 51% in Taichung.',
                ('measure', 'clock', 'star', 'trips'), DM)]),
        S('Lines up possible routes', 'It finds several good ways to get there, and leaves out the silly ones.',
          'It probably treats the map as dots joined by lines, and searches for low-time paths between two dots.',
          'Probably shortest-path search on a preprocessed road graph, as in published work on contraction hierarchies.',
          ('path', 'pin', 'car', 'routes'), 'Standard practice. DeepMind’s post names the routing system, not its method', 'guess'),
        S('Puts the fastest first', 'It adds up the time for each way and shows you the quickest.',
          'It adds the predicted times along each candidate route and ranks the routes by arrival time.',
          'Supersegment travel times are combined with candidates from the routing system, then ranked by ETA.',
          ('rank', 'car', 'clock', 'routes'), DM, eq='arrival = now + predicted time of every stretch'),
    ],
    ('Plan for traffic you haven’t met', 'What matters isn’t the road right now. It’s the road when you get there, so it guesses the future of every street on your way.',
     'Live speeds show the present and past patterns show the usual next step. Linking the roads shows how trouble moves between them.',
     'It predicts spatiotemporal state over a road graph, then optimizes over predicted travel times, not observed ones.',
     'The weather forecast', 'It starts with today’s weather and works out where it’s heading, because you need to know about tomorrow.'))

H3 = 'Uber Engineering, H3, 2018'
UM = 'Uber’s page on matching'
UBER = P('Uber', 'https://www.uber.com/',
    'It waits a few seconds, then pairs a whole group of riders and drivers at once.',
    'It waits a moment, then pairs lots of people and cars so everyone waits less.',
    'It indexes supply and demand on a hexagonal grid and solves rider and driver assignment in batches.',
    SKETCH + 'Uber doesn’t publish its full matching or pricing rules.',
    [
        S('Covers the city in hexagons', 'It lays a honeycomb over the map. Every car and every rider falls inside one cell.',
          'It swaps exact positions for grid cells, so “who’s nearby?” becomes “who’s in this cell and the ones around it?”',
          'H3 is a hierarchical hexagonal index with 64-bit cell IDs. All six neighbors are about equally far from the center.',
          ('map', 'car', 'pin', 'cars'), H3, parts=[
              S('Avoids squares', 'On a square grid, corner neighbors are farther away than side ones. In a honeycomb, they’re all the same.',
                'Equal distances make it simpler to measure how things spread from one cell to the next.',
                'Hexagons have one neighbor distance. Squares have two and triangles have three. Hexagons also reduce quantization error for movement.',
                ('compare', 'cube', 'dot', 'cells'), H3)]),
        S('Counts riders and cars', 'If a cell has lots of riders and few cars, the price there goes up.',
          'It compares requests with free drivers in each area and adjusts the price when they don’t match.',
          'Surge pricing measures supply and demand per hexagon. The multiplier’s formula isn’t public.',
          ('score', 'person', 'coin', 'riders'), H3),
        S('Predicts the pickup time', 'The closest car might be across a river. It works out how long the drive really takes.',
          'It estimates the drive over real roads, then corrects that guess using what happened on past trips.',
          'DeepETA predicts the gap between the routing engine’s ETA and the observed outcome, then adds it back.',
          ('path', 'car', 'person', 'streets'), 'Hu et al. 2022, Uber’s DeeprETA paper', eq='time = map estimate + learned correction'),
        S('Waits a few seconds', 'It doesn’t grab the first car. It waits a moment to see who else needs one.',
          'A short pause lets more riders and drivers collect, which opens up better combinations.',
          'Requests accumulate in a short batch window, replacing the early greedy, nearest-driver dispatch.',
          ('collect', 'person', 'car', 'requests'), UM),
        S('Pairs everyone at once', 'You might get the second-closest car, because that saves someone else a very long wait.',
          'It picks the set of pairs with the lowest wait overall. In Uber’s example, two riders wait 8 minutes in total, not 11.',
          'This is an assignment problem: choose rider and driver pairs to reduce average wait across the batch.',
          ('pair', 'person', 'car', 'rides'), UM, eq='4 + 4 = 8 minutes, not 2 + 9 = 11'),
    ],
    ('The closest car isn’t always best', 'Giving everyone the nearest car sounds fair, but someone ends up waiting ages. Looking at everyone together makes the total wait shorter.',
     'Each pair affects every other pair. A pause of a few seconds lets it compare whole sets of pairs, not one at a time.',
     'Batching turns greedy dispatch into a global assignment, trading a little latency for lower total wait.',
     'A bank of elevators', 'In many tall buildings, one computer decides which elevator answers, so the nearest one may pass you by.'))

OC = 'Netflix Open Connect overview'
PT = 'Netflix Tech Blog, per-title encoding, 2015'
NETFLIX = P('Netflix', 'https://www.netflix.com/',
    'It guesses what your area will watch and puts it nearby the night before.',
    'It guesses what people near you will watch, and moves it close by before they press play.',
    'It encodes each title to its own bitrate ladder, prepositions files on ISP-hosted caches, and adapts quality on the device.',
    SKETCH + 'Netflix doesn’t publish its popularity formulas.',
    [
        S('Makes many versions', 'Every show is saved many times, from small and blurry to big and sharp, so there’s one for any internet speed.',
          'It prepares each title in many sizes and qualities before anyone watches.',
          'Each title is encoded at many resolution and bitrate pairs, known as a bitrate ladder.',
          ('split', 'photo', 'photo', 'versions'), PT, parts=[
              S('Treats a cartoon differently', 'A flat cartoon needs far less data than an explosion, so each show gets its own recipe.',
                'It tests how hard each title is to shrink. Simple ones look sharp with less data, so the savings are large.',
                'Per-title encoding fits the ladder to the convex hull of trial encodes. Later work does this for each shot.',
                ('measure', 'photo', 'star', 'titles'), PT)]),
        S('Guesses tomorrow’s hits', 'It looks at what people in each place have been watching, and guesses what they’ll want next.',
          'It ranks titles by expected viewing in each region, using past viewing and forecasts for new releases.',
          'Popularity is computed by region. It decides which files each cluster holds and how many copies.',
          ('rank', 'photo', 'star', 'shows'), OC + ' and “Netflix and Fill”'),
        S('Ships shows overnight', 'While most people sleep, it sends tomorrow’s shows to boxes all over the world.',
          'It copies files during quiet hours, when the network has room to spare. The boxes also copy from each other.',
          'Appliances download updates in off-peak fill windows, from their peers or from upstream sources.',
          ('schedule', 'photo', 'server', 'copies'), OC),
        S('Hides boxes near you', 'Your show probably comes from a box inside your own internet company, not from far away.',
          'Netflix gives its storage boxes to internet providers for free, so video travels a short distance.',
          'Open Connect Appliances sit inside ISP networks or at exchange points. They store and serve files, and hold no member data.',
          ('nearest', 'server', 'person', 'boxes'), OC),
        S('Splits the work', 'When you press play, one computer checks your account. Another one, close by, sends the show.',
          'Netflix’s own services on Amazon check your account and hand your device a list of nearby boxes that have the file.',
          'The control plane in AWS handles authorization and steering by file availability, health and network proximity. Appliances serve over HTTPS.',
          ('send', 'phone', 'server', 'requests'), OC),
        S('Changes quality as you watch', 'If your internet slows down, it swaps to a smaller version, so the show doesn’t stop.',
          'Your device loads the show in short pieces. It chooses the quality of each piece from your speed and how much it has saved up.',
          'Adaptive bitrate selection runs on the client. In Netflix A/B tests, choosing from buffer level alone cut rebuffering by 10 to 20%.',
          ('loop', 'phone', 'photo', 'pieces'), 'Huang et al. 2014, tested in Netflix’s player'),
    ],
    ('Move it before anyone asks', 'The fastest way to send you a show is to have it next door already. So it does the slow part last night.',
     'Good guesses turn a rush-hour problem into an overnight one. By evening, most of the work is already done.',
     'Accurate demand forecasts allow proactive caching, which moves traffic off-peak and onto short network paths.',
     'Your corner store', 'It stocks the milk before you wake up, so you don’t have to drive to the farm.'))

DDPM = 'Ho et al. 2020'
DIFFUSION = P('Diffusion models', 'https://arxiv.org/abs/2006.11239',
    'It learns to remove a little noise, then runs that from pure static until a picture appears.',
    'It learns to clean up a messy picture, then starts with pure mess and cleans until there’s a photo.',
    'Denoising diffusion: a fixed Gaussian noising chain, an ε-predicting U-Net, and 1,000 learned reverse steps.',
    SKETCH + 'This is the 2020 DDPM paper. Later systems changed the sampler, the network and the space it works in.',
    [
        S('Buries the photo in noise', 'It takes a real photo and adds a bit of TV static, again and again, until only static is left.',
          'It adds a small amount of random noise 1,000 times. This half has nothing to learn. It just makes practice material.',
          'q is a fixed Markov chain with T = 1000 and β rising linearly from 10⁻⁴ to 0.02.',
          ('chance', 'photo', 'dot', 'pixels'), DDPM, parts=[
              S('Jumps to any step', 'It can skip straight to “very messy” without doing every step.',
                'Many small doses of noise add up to one big dose, so any step can be made in one go.',
                'With ᾱ as the running product of 1 − β, x at step t is Gaussian given the clean image.',
                ('schedule', 'photo', 'dot', 'steps'), DDPM, eq='xₜ = √ᾱₜ x₀ + √(1 − ᾱₜ) ε')]),
        S('Guesses the noise', 'It’s shown a messy photo and has to say which specks are mess. It practices until it’s very good.',
          'It sees a noisy image and predicts the exact noise that was added. The answer is known, so every try can be marked.',
          'Predicting ε with unweighted MSE down-weights small t relative to the variational bound, and gave better samples.',
          ('learn', 'photo', 'dot', 'guesses'), DDPM, eq='loss = ‖ε − ε_θ(xₜ, t)‖²'),
        S('Looks at every scale', 'It looks at the whole picture and at tiny bits of it, so faces keep their shape and their freckles.',
          'It shrinks the image to see its layout, then grows it back to fix the details, passing notes between the sizes.',
          'A U-Net on a Wide ResNet backbone with group norm, and self-attention at 16 × 16. About 114M parameters at 256 × 256.',
          ('build', 'photo', 'cube', 'layers'), DDPM + ', Appendix B', parts=[
              S('Tells it how noisy', 'It’s told how messy the photo is, so it knows how hard to scrub.',
                'One network handles all 1,000 steps, so each step’s number goes in with the image.',
                't enters through a sinusoidal position embedding, added in every residual block.',
                ('measure', 'clock', 'dot', 'steps'), DDPM + ', Appendix B')]),
        S('Walks back from static', 'Now it starts with pure static and cleans a little at a time. A picture nobody has seen comes out.',
          'It starts from random noise, subtracts the noise it predicts and repeats 1,000 times.',
          'Each reverse step subtracts scaled ε_θ and rescales. FID was 3.17 on unconditional CIFAR-10.',
          ('loop', 'dot', 'photo', 'steps'), DDPM + ', Algorithm 2', eq='xₜ₋₁ = (xₜ − βₜ ε_θ ÷ √(1 − ᾱₜ)) ÷ √αₜ + σₜ z', parts=[
              S('Adds a little noise back', 'After each clean-up, it sprinkles in a tiny bit of new mess. That keeps the pictures different.',
                'Each step except the last adds a small fresh dose of randomness.',
                'z is drawn from N(0, I) for t > 1. The update resembles Langevin dynamics with ε_θ as a learned score.',
                ('merge', 'photo', 'dot', 'images'), DDPM)]),
    ],
    ('Learn to undo a small step', 'Making a photo from nothing is hard. Cleaning up a little mess is easy. So it does the easy thing 1,000 times.',
     'Destroying an image is simple and needs no learning. Learning to undo one small step, then repeating it, gives you a generator.',
     'Generation becomes a sequence of near-Gaussian denoising problems, trained by regression with no adversary.',
     'Restoring an old painting', 'You don’t fix it in one go. You clean a small layer, look again and repeat.'))

# Which part's animation each home card shows
for project, part in ((SHAZAM, 0), (CHATGPT, 4), (MAPS, 4), (UBER, 4), (NETFLIX, 3), (DIFFUSION, 3)):
    project['art'] = part

FAMOUS = {'shazam': SHAZAM, 'diffusion': DIFFUSION, 'chatgpt': CHATGPT, 'google-maps': MAPS, 'uber': UBER, 'netflix': NETFLIX}
