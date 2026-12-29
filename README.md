# Deconstructify

Reverse engineer anything. Paste a site, a repo or a paper. It opens as a sealed machine: pull the lid off, follow the parts in order, then drag one away to see what breaks.

Deconstructify takes a project apart, layer by layer. Each step has a moving picture and a short explanation. A slider sets the level, from simple to technical.

## Try it

Open `index.html` in a browser. It needs no install and no server.

It comes with three projects:

- **Hinge**, from Hinge's own pages and interviews. Its code is private, so some steps are marked as guesses.
- **Shazam, Diffusion models, ChatGPT, Google Maps, Uber and Netflix**, from papers and posts by the people who built them.
- **[Roughly Here](https://roughlyhere.com/)** by Gage Berghoff, from its public code.
- **[The Berlin Wall, reconstructed](https://mackgrenfell.com/berlin-wall)** by Mack Grenfell, from his write-up.

The makers did not build or endorse this project.

## Taking new links apart

The nine built-in projects work anywhere. A new link needs Claude, so the public site sends it to a small server in `worker/`. Until the server is set up, the site hides the link box.

The server is a Cloudflare Worker named `deconstructify`. Cloudflare builds it from the `worker/` folder each time `main` changes. To set up your own copy:

1. In Cloudflare, create a Worker from this repo and set its root directory to `/worker`.
2. In the Worker's settings, add a secret named `ANTHROPIC_API_KEY`. The key stays on the server.
3. Put the server's address in `src/config.json`, then run the build.

The server allows 25 new breakdowns a day in total, and 5 for each visitor. It saves each finished breakdown for 30 days, so a repeat visit is instant and free. You can change the limits in `worker/wrangler.jsonc`.

## How it is built

| File | What it holds |
|---|---|
| `index.html` | The finished page. The build script writes it. |
| `src/page.html` | Layout, styles and app code |
| `src/scenes.js` | 27 moving scenes, such as pairing, ranking and scanning |
| `src/models/` | The live globe and wall |
| `src/hinge.py` | The Hinge breakdown |
| `src/famous.py` | Shazam, diffusion models, ChatGPT, Google Maps, Uber and Netflix, from their makers’ papers and engineering posts |
| `src/parts.py` | Each part's technical name, what fails without it, and source links |
| `src/detail.py` | The Technical text for the main parts |
| `src/bench.js` | The workbench: the lid, the parts, dragging and breaking |
| `src/prompts.js` | The instructions for a new breakdown |
| `src/config.json` | The address of the server |
| `worker/` | The server |
| `src/build.py` | The other two breakdowns, and the build |

To change something, edit a file in `src/`, then run:

```bash
python3 src/build.py
```

## Notes

- The moving scenes are sketches of each idea. Their numbers are made up.
- On the Technical setting, each step shows its evidence: **Observed**, **Documented** or **Inferred**.
- The globe's coastlines come from [Natural Earth](https://www.naturalearthdata.com/), which is in the public domain.
