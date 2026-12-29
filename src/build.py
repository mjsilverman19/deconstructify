"""Builds index.html from the page, the scenes, the live models and the project data.

Run: python3 src/build.py
"""
import json
import sys
from pathlib import Path

SRC = Path(__file__).parent
sys.path.insert(0, str(SRC))
sys.dont_write_bytecode = True
from hinge import HINGE
from excalidraw import EXCALIDRAW
from famous import FAMOUS
from parts import finish
e=lambda x:json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
def P(name,how,sig='',kind='',f='',eq='',parts=()):
    d=dict(name=name,how=how)
    if sig:d.update(signal=sig,kind=kind)
    if f:d['f']=f
    if eq:d['eq']=eq
    if parts:d['parts']=list(parts)
    return d
rh=dict(v=4,title='Roughly Here',url='https://roughlyhere.com/',what='It finds where you are from how long servers take to answer.',model='The globe is a model with 17 simulated servers. Tap it to move.',html=open(SRC/'models/globe.html').read(),parts=[
P('Times servers','Your browser sends small requests to servers in known places and measures each reply.','The server counter climbs to 56.','seen','times',parts=[
 P('Starts wide','The first 18 servers are spread across the globe.','The first servers in our run were Queretaro and Geneva.','seen','wide',parts=[P('Picks the farthest next','It adds the server that is farthest from the ones it already has. This covers the globe with few requests.','src/probe/plan.ts','code','wide')]),
 P('Moves closer','It times 24 servers near its first guess, then 14 more near its next guess.','At server 23, it timed Chicago while the pin sat near Minneapolis.','seen','near'),
 P('Keeps the fastest reply','It sends at least four requests to each server and keeps the shortest time. Traffic can only make a reply slower.','src/probe/index.ts','code','fastest',parts=[
  P('Asks for no content','It uses HEAD requests, which return no page. Less data means less extra time.','README.md','code','fastest'),
  P('Avoids saved copies','It adds a random number to each address, so the browser can’t answer from its cache.','src/probe/index.ts','code','fastest')]),
 P('Checks the nearest again','It times the eight nearest servers once more, one at a time, so the requests don’t slow each other down.','src/probe/index.ts','code','again')]),
P('Turns time into distance','Each delay sets the farthest you could be from that server.','Each server shows a distance with a ≤ sign.','seen','dist',parts=[
 P('Halves the round trip','The time covers the trip there and back. Half of it covers the distance once.','docs/MATH.md','code','half','one way = round trip ÷ 2'),
 P('Multiplies by the speed of light','Light in glass fiber covers at most 205.2 km each millisecond.','docs/MATH.md','code','speed','farthest = one way × 205.2 km',parts=[P('Adds a margin','Some servers have only a rough address. It adds that uncertainty to the limit, so it never rules out the right place.','docs/MATH.md','code','speed','farthest = one way × 205.2 + server uncertainty')]),
 P('Draws a ring','You must be inside the ring around every server.','A white ring closes in as replies arrive.','seen','ring')]),
P('Solves for the spot','It finds the place that best fits every delay at once.','The heat map tightens into one area.','seen','solve',parts=[
 P('Rules places out','It drops every place that falls outside any ring.','docs/MATH.md','code','rule'),
 P('Tests a grid','It scores a grid of points, 2 degrees apart. The score shows how well a point explains the delays.','docs/MATH.md','code','grid'),
 P('Removes your lag','Your Wi-Fi and modem add the same delay to every reply. It solves for that delay and your location together.','The results panel shows “Local delay 8 ms”.','seen','lag','delay = lag + stretch × straight-line fiber time',parts=[
  P('Allows for detours','Cables rarely run straight. The stretch value makes every route up to 2.2 times longer.','docs/MATH.md','code','routes'),
  P('Trusts late replies less','A detour or traffic can make a reply late. Nothing can make it early. So a late reply gets less weight.','docs/MATH.md','code','lag','weight = 1 ÷ (1 + lateness²)')]),
 P('Zooms in','It searches again around the best point, five times. Each pass uses steps one fifth as big.','docs/MATH.md','code','zoom'),
 P('Prefers likely places','When two places fit equally well, it favors land and areas with city lights.','docs/MATH.md','code','land')]),
P('Follows the cables','It estimates the real path under the sea, which is longer than a straight line.','Faint cable lines cross the oceans on the globe.','seen','routes',parts=[
 P('Maps 293 cables','Most paths come from OpenStreetMap. The rest are approximate routes that the project works out.','docs/MATH.md','code','routes'),
 P('Finds the shortest path','It joins cables and land routes into one network and finds the shortest way through (Dijkstra’s algorithm).','src/network/index.ts','code','routes')]),
P('Draws the result','It turns the scores into a picture you can turn and zoom.','The page has a globe, a pin and a color scale from low to high.','seen','heat',parts=[
 P('Colors the likely area','Bright places fit the delays best.','The scale on the page is labeled “likelihood”.','seen','heat'),
 P('Uses 3D when it can','It draws the globe with three.js. Without WebGL, it draws a flat version.','Our run showed “2D mode (WebGL unavailable)”.','seen','globe')])])
w='The maker’s write-up'
bw=dict(v=4,title='The Berlin Wall',url='https://mackgrenfell.com/berlin-wall',what='It rebuilds 5.3 km of the Wall as it looked in June 1984.',model='The wall is a model with 10 made-up photos. Tap it for a new pile.',html=open(SRC/'models/wall.html').read(),parts=[
P('Collects the photos','It starts with 906 photos of the western side from the German Federal Archives.','Each view links to a numbered archive photo.','seen','pile',parts=[P('Relies on overlap','The photographers stopped every few meters, so many neighboring photos show some of the same wall.',w,'code','pile')]),
P('Finds the overlaps','It matches photos that show the same paint, then joins them into 131 strips.',w,'code','join',parts=[P('Uses an AI model to match','GPT‑6.3 Astra looked for the overlaps.',w,'code','join'),P('Marks doubtful joins','Some joins are uncertain. Without them, the total drops from 5.3 km to 2.95 km.','A chart in the write-up lets you exclude doubtful joins.','seen','slip')]),
P('Checks the seams','The gaps between concrete panels must line up across a join.',w,'code','join',parts=[P('Uses panels as a ruler','Seams are about 1.2 m apart. Counting them gives the distance between two points.',w,'code','join','distance = panels × 1.2 m')]),
P('Redraws the graffiti','It writes the real words in the real places, with new lettering and drawings.','The page says the photos are in copyright, so it can’t show them.','seen','copy'),
P('Places it in Berlin','It puts each strip on a map and leaves gaps where it has no photos.','One view says “placed to within 4 m”.','seen','join',parts=[P('Method not explained','The write-up doesn’t say how the strips were placed. It may use street names and landmarks in the photos.','No source found','guess','join')])])

LV={
'Times servers':("Your browser says hello to servers around the world and times how long each one takes to answer.","The browser probes up to 56 anchors, drawn from 238 cloud endpoints in 43 countries, and records the round-trip time (RTT) of each."),
'Starts wide':("It first asks servers that are far apart, to get a rough idea.","Round one probes 18 scouts, chosen by farthest-first traversal over Tier-1 providers."),
'Picks the farthest next':("Each new server is as far as possible from the others.","Farthest-first traversal: each step adds the anchor with the largest minimum distance to the chosen set."),
'Moves closer':("Then it asks servers near its first guess.","Two adaptive rounds probe 24 and then 14 anchors nearest the interim estimate, with at most two per metro area."),
'Keeps the fastest reply':("It asks each server a few times and keeps the quickest answer.","It takes the minimum RTT of at least four samples. Queueing delay is never negative, so the minimum is the least biased sample."),
'Asks for no content':("It asks for almost nothing, so the answer comes back fast.","It sends HTTP HEAD requests, so the response has headers and no body."),
'Avoids saved copies':("It makes sure the answer comes from the server itself.","A random query string defeats the HTTP cache, so every sample crosses the network."),
'Checks the nearest again':("It double-checks the closest servers, one by one.","It re-times the eight closest non-outlier anchors with four samples each at a concurrency of 1."),
'Turns time into distance':("A quick answer means the server is close. A slow one means it could be far.","Each RTT gives a hard upper bound on great-circle distance, because no signal beats light in fiber."),
'Halves the round trip':("The message goes there and back, so half the time is one way.","One-way delay is taken as RTT ÷ 2. This stays a safe upper bound on distance even when the two directions differ."),
'Multiplies by the speed of light':("Light is fast, but it has a speed limit. That limit gives the distance.","The bound uses 205.2 km/ms, the speed in SMF-28 fiber plus a 0.5% margin for the shape of the Earth. The model itself uses 200 km/ms."),
'Adds a margin':("It leaves a little room for error.","Each anchor carries a location uncertainty in km, which is added to its bound."),
'Draws a ring':("It draws a circle around each server. You are somewhere inside it.","Each bound is a spherical disc centered on the anchor. The feasible region is the intersection of all the discs."),
'Solves for the spot':("It looks for the one place that makes sense for every answer.","It maximizes a Gaussian log-likelihood plus a weak prior over the feasible region, after fitting lag and stretch."),
'Rules places out':("Any place outside a circle can’t be right, so it goes.","It rejects a grid cell when its distance to any anchor exceeds that anchor’s bound."),
'Tests a grid':("It tries thousands of places and scores each one.","It evaluates the likelihood on a global 2° grid of the cells that remain."),
'Removes your lag':("Your own internet adds a small delay to everything. It works that out and takes it away.","It solves for a fixed offset and a route stretch by box-constrained ridge least squares, over three reweighted rounds. GPS receivers solve for clock bias in a similar way."),
'Allows for detours':("Cables wander, so the real trip is longer than a straight line.","The stretch factor k lies between about 1.05 and 2.2, with a weak prior centered on 1.45."),
'Trusts late replies less':("A slow answer may have hit traffic, so it counts for less.","Asymmetric Cauchy weights reduce the influence of late residuals only. Early residuals keep full weight."),
'Zooms in':("It looks closer and closer at the best place.","Five nested 13 × 13 searches refine the maximum. Each divides the step size by 5."),
'Prefers likely places':("If it’s a tie, it picks land over sea and cities over desert.","A weak log-prior adds 1.0 for land and up to 1.5 for NASA night-light brightness."),
'Follows the cables':("Messages cross the sea through cables, and those take the long way round.","A routing graph estimates path length per anchor and adds the excess over the great-circle distance to the model."),
'Maps 293 cables':("It knows where the big undersea cables run.","240 cables come from OpenStreetMap. The other 53 trunks are routed with A* on a 0.25° ocean grid."),
'Finds the shortest path':("It works out the shortest trip along those cables.","Dijkstra’s algorithm runs over 420 nodes, with a cost multiplier of 1.22 on land links."),
'Draws the result':("It shows the answer on a globe you can spin.","A shader maps relative likelihood to color, normalized to the peak."),
'Colors the likely area':("The brighter the glow, the more likely you’re there.","The likely area is the 68% contour, widened when the residuals are larger than the noise model expects."),
'Uses 3D when it can':("Most devices get a 3D globe. Older ones get a flat one.","The WebGL view uses three.js. A 2D canvas renderer takes over when WebGL is missing."),
'Collects the photos':("It starts with hundreds of old photos of the Wall.","The source set is Bild 210 in the Bundesarchiv: 1,165 photos found, 906 used."),
'Relies on overlap':("The photographers took so many that each photo shows a bit of the next.","Overlap between neighboring frames makes pairwise joining possible."),
'Finds the overlaps':("It spots the same paint in two photos and puts them side by side.","Pairwise matching chains the photos into 131 panoramas, 5.30 km in total."),
'Uses an AI model to match':("An AI looked at the photos to find the matching bits.","The maker used GPT‑6.3 Astra for overlap detection. The prompts and settings aren’t published."),
'Marks doubtful joins':("Some matches are less certain, and he says so.","Excluding doubtful joins cuts the total from 5.30 km to 2.95 km."),
'Checks the seams':("The lines between the concrete slabs have to line up too.","The seams give a second, independent check on each join found from paint."),
'Uses panels as a ruler':("Every slab is the same width, so counting slabs measures the Wall.","At about 1.2 m per panel, ten panel widths separate the two panels that he traced to Rodalben."),
'Redraws the graffiti':("He can’t show the photos, so he draws the words again.","The text and its position come from the photos. The lettering and drawings are synthetic because the photos are in copyright."),
'Places it in Berlin':("Every piece goes back to its real spot on the map.","Strips are placed along the Wall’s line, with a stated error for each view, such as 4 m."),
'Method not explained':("He doesn’t say how he found each spot.","The write-up doesn’t document how strips were tied to map positions."),
}
SCN={'Uses an AI model to match':dict(kind='compare',item='photo',label='photos'),'Uses panels as a ruler':dict(kind='measure',item='photo',label='panels'),'Places it in Berlin':dict(kind='map',item='photo',label='strips'),'Method not explained':dict(kind='scan',item='pin',label='places')}
def lv(ps):
    for p in ps:
        p['easy'],p['tech']=LV[p['name']]
        if p['name'] in SCN:p['scene']=SCN[p['name']]
        lv(p.get('parts',[]))
lv(rh['parts']);lv(bw['parts'])
rh.update(easy='It guesses where you are by timing how fast the internet answers.',tech='It estimates location from round-trip times to known servers, bounded by the speed of light in fiber.')
bw.update(easy='It puts the Berlin Wall back together from old photos.',tech='It joins 906 overlapping archive photos into 131 strips and redraws 5.3 km of the Wall as of June 1984.')

# The ending: the one idea to remember, and a familiar thing that uses it too.
rh['end']=dict(trick='Nothing can outrun light',easy='Every answer needs time to travel, and nothing travels faster than light. So each reply time tells you how far away you could be.',how='Each reply time caps your distance from one server. With many servers, only a small area fits every limit, and that area is where you are.',tech='Light in fiber covers about 200 km per ms, so RTT gives an upper bound on distance. Intersecting the bounds and fitting the residual delays leaves one likely region.',also='GPS',why='Your phone times signals from satellites and turns each time into a distance.')
bw['end']=dict(trick='Every photo shows a bit of the next',easy='If two photos show the same paint, they belong side by side. Do that again and again, and the whole Wall comes back.',how='One shared patch joins two photos. A chain of those joins turns hundreds of small views into long strips, and the slab lines check each join.',tech='Pairwise overlaps form a graph of photos. Its connected chains become 131 strips, and the panel seams give an independent check on each join.',also='Phone panoramas',why='Your phone finds what two shots share, lines them up and joins them.')
HINGE['end']=dict(trick='A match has to work both ways',easy='It’s not enough that you’d like someone. Hinge also guesses if they’d like you, and it looks for two people who would both say yes.',how='It guesses your interest and theirs, then multiplies the two. The rest of the app decides when you see that person, and when it asks you to pay.',tech='Ranking needs both directions of preference. The product of two one-way probabilities falls to zero when either side has no interest.',also='Swapping lunches',why='A trade only happens if you want mine and I want yours.')

page = (SRC/'page.html').read_text()
prompts = (SRC/'prompts.js').read_text()
page = page.replace('%%PROMPTS%%', prompts)
# The address of the server that takes new links apart. Leave it empty to hide the link box.
page = page.replace('%%API%%', json.loads((SRC/'config.json').read_text())['api'].rstrip('/'))
(SRC.parent/'worker/src/prompts.js').write_text(prompts.replace('// Edit it here. src/build.py copies it into worker/src/.', '// This is a copy. Edit src/prompts.js, then run src/build.py.') + 'export { takeApartPrompt, deeperPrompt };\n')
page = page.replace('%%SCENES%%', (SRC/'scenes.js').read_text() + (SRC/'live.js').read_text() + (SRC/'bench.js').read_text())
# The first project here is the first card on the home screen.
page = page.replace('%%OWN%%', e(finish({'hinge': HINGE, 'excalidraw': EXCALIDRAW, **FAMOUS, 'roughly-here': rh, 'berlin-wall': bw})))
(SRC.parent/'index.html').write_text(page)
