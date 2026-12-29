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

## What works where

The three built-in projects work anywhere. Taking apart a **new link** needs Claude, so it works only when the page runs as a Claude artifact. Other copies hide the link box.

## How it is built

| File | What it holds |
|---|---|
| `index.html` | The finished page. The build script writes it. |
| `src/page.html` | Layout, styles and app code |
| `src/scenes.js` | 27 moving scenes, such as pairing, ranking and scanning |
| `src/models/` | The live globe and wall |
| `src/hinge.py` | The Hinge breakdown |
| `src/build.py` | The other two breakdowns, and the build |

To change something, edit a file in `src/`, then run:

```bash
python3 src/build.py
```

## Notes

- The moving scenes are sketches of each idea. Their numbers are made up.
- On the Technical setting, each step shows its evidence: **Seen**, **Source** or **Guess**.
- The globe's coastlines come from [Natural Earth](https://www.naturalearthdata.com/), which is in the public domain.
