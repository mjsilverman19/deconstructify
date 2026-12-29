# Deconstructify

Learn how anything works.

Deconstructify takes a project apart, layer by layer. Each step has a moving picture and a short explanation. A slider sets the level, from simple to technical.

## Try it

Open `index.html` in a browser. It needs no install and no server.

It comes with three projects:

- **Hinge**, from Hinge's own pages and interviews. Its code is private, so some steps are marked as guesses.
- **[Roughly Here](https://roughlyhere.com/)** by Gage Berghoff, from its public code.
- **[The Berlin Wall, reconstructed](https://mackgrenfell.com/berlin-wall)** by Mack Grenfell, from his write-up.

The makers did not build or endorse this project.

## Taking new links apart

The three built-in projects work anywhere. A new link needs Claude, so the public site sends it to a small server in `worker/`. Until the server is set up, the site hides the link box.

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/mjsilverman19/deconstructify/tree/main/worker)

1. Tap the button, then sign in to Cloudflare and GitHub.
2. Paste a [Claude API key](https://platform.claude.com/settings/keys) when it asks. The key stays on the server.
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
- On the Technical setting, each step shows its evidence: **Seen**, **Source** or **Guess**.
- The globe's coastlines come from [Natural Earth](https://www.naturalearthdata.com/), which is in the public domain.
