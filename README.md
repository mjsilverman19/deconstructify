# Deconstructify

Reverse engineer anything. Paste a site, a repo or a paper. A scan reads its own code, formulas or text and picks out the signals. Each signal opens into an animation of what that line does. At the end, pull a part out to see what breaks.

The pieces of a line light up when the animation reaches them. You can drag the timeline, look inside a part, or switch the captions to Technical.

## Try it

Open `index.html` in a browser. It needs no install and no server.

It comes with ten projects:

- **Hinge**, from its engineers' [paper](https://dl.acm.org/doi/10.1145/3774935.3807906) and the names in a [published teardown](https://berispills.substack.com/p/i-decompiled-hinge-the-princess-is) of its Android app. A name shows that something exists in the app, not how the servers use it.
- **[Excalidraw](https://excalidraw.com/)**, from the code that it sends to every browser.
- **Shazam, Diffusion models, ChatGPT, Google Maps, Uber and Netflix**, from papers and posts by the people who built them.
- **[Roughly Here](https://roughlyhere.com/)** by Gage Berghoff, from its public code.
- **[The Berlin Wall, reconstructed](https://mackgrenfell.com/berlin-wall)** by Mack Grenfell, from his write-up.

The makers did not build or endorse this project.

## Taking new links apart

The ten built-in projects work anywhere. A new link needs Claude, so the public site sends it to a small server in `worker/`. Until the server is set up, the site hides the link box.

The server is a Cloudflare Worker named `deconstructify`. Cloudflare builds it from the `worker/` folder each time `main` changes. To set up your own copy:

1. In Cloudflare, create a Worker from this repo and set its root directory to `/worker`.
2. In the Worker's settings, add a secret named `ANTHROPIC_API_KEY`. The key stays on the server.
3. Put the server's address in `src/config.json`, then run the build.

The server allows 100 new breakdowns a day in total, and 5 for each visitor. A run that fails does not count. The day starts at midnight UTC. It saves each finished breakdown for 30 days, so a repeat visit is instant and free. You can change the limits in `worker/wrangler.jsonc`.

The home page lists recent projects that visitors took apart. A project is listed only if its address is a site, a public repository or an arXiv paper with no private parts in the link, and if most of its parts have evidence. To hide one, add a word from its title or link to `HIDE` in `worker/wrangler.jsonc`.

## How it is built

| File | What it holds |
|---|---|
| `index.html` | The finished page. The build script writes it. |
| `src/page.html` | Layout, styles and app code |
| `src/scenes.js` | 27 moving scenes, such as pairing, ranking and scanning |
| `src/models/` | The live globe and wall |
| `src/live.js` | The scenes made for Hinge and Excalidraw |
| `src/hinge.py`, `src/excalidraw.py` | Those two breakdowns |
| `src/excalidraw.json` | The lines that the scan reads in Excalidraw's code |
| `src/walls.py` | The lines that the scan reads for the other projects |
| `src/famous.py` | Shazam, diffusion models, ChatGPT, Google Maps, Uber and Netflix, from their makers’ papers and engineering posts |
| `src/parts.py` | Each part's technical name, what fails without it, and source links |
| `src/detail.py` | The Technical text for the main parts |
| `src/bench.js` | The workbench at the end, where you pull parts out |
| `src/prompts.js` | The instructions for a new breakdown |
| `src/config.json` | The address of the server |
| `worker/src/probe.js` | Reads a site's code, a GitHub repository or an arXiv paper, and picks the lines for the scan |
| `worker/` | The server |
| `src/build.py` | The other two breakdowns, and the build |

To change something, edit a file in `src/`, then run:

```bash
python3 src/build.py
```

## Notes

- The moving scenes are sketches of each idea. Their numbers are made up.
- Each step shows its confidence, from the evidence alone. High: the exact line is in the project's own code or paper. Good: a linked source states it, or it was seen at work. Fair: a source is named but not linked, or part of the step is out of sight. Low: worked out, not stated.
- The globe's coastlines come from [Natural Earth](https://www.naturalearthdata.com/), which is in the public domain.
