Protomath is a first course in mathematical proof for adults who know arithmetic. It works through definitions, agreements and proofs one question at a time, with dot and line figures the reader moves, on a page set in the Arithmology style.

The course follows a curriculum of fourteen modules, the tech tree in `curriculum/`. Seven are written, in the reading order A, B, C, E, D, H, F:

- **Module A, make pairs.** Facts about even and odd numbers, proved from agreements the reader accepts.
- **Module B, beat a list.** There is no largest whole number, and the primes never run out.
- **Module C, send less.** The shortest message for a game about sums, by way of remainders and Gauss's congruences.
- **Module E, change the draw.** How much a message tells when the number is drawn by chance: surprise counted in halvings, questions that halve, and messages of different lengths that can still be read without gaps.
- **Module D, read a promise.** What ‘every’, ‘some’, ‘not’ and ‘if’ promise, and what it takes to keep or break each kind, as far as sets and functions.
- **Module H, compare shares.** Shares of a whole written with two counts, found equal, added and taken of one another by cutting the whole into equal pieces; then the chances of a fair draw, and the averages they weight, as far as the average surprise of a draw.
- **Module F, move on the grid.** An address for every square, counted from an agreed corner; steps past zero to the negative numbers, where subtracting a move is adding its opposite; moves as pairs of changes that can be made from any square; and the shortest walk between two squares.

### Run it

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open http://localhost:8765. The course is one file, `index.html`, with no build step.

It takes its look from the Arithmology style at https://arithmology.mikkokotila.com/style/: one stylesheet and three scripts, which draw every formula and keep what is drawn on the line grid. The stylesheet in turn loads Noto Sans from Google Fonts and JuliaMono from jsDelivr, so the page needs a network connection to look as designed.

The reader's progress and appearance settings are saved in the browser, under the address the page was opened from. Keep opening it at http://localhost:8765 to keep the same progress.

### Files

- `index.html`: the whole course. That means the text and figures of every module, the course map, and the appearance drawer that the running head opens.
- `curriculum/math-tech-tree.html`: the curriculum, with fourteen chapters, 76 moves and the design notes. Each chapter is a module, and each move is a part of it.
- `review/`: screenshots taken for review on 18 and 19 December 2026, and `audit.md`, a check of the work against every turn of the author's brief.
- `tools/mkwalk.py`: builds the test copy described below.
- `tools/inventory.py`: lists every fixed value left in the page's own style rules.
- `CLAUDE.md`: the standard every module is written to, and how to test a change.

### Test a change

```bash
python3 tools/mkwalk.py
```

This builds `_walk.html`, which git ignores. It has the developer hooks on, and storage keys of its own, so a test never touches saved progress. Open it at http://127.0.0.1:8765/_walk.html, a different address with its own storage. Drive it from the browser console:
- `__pm.go('C')` opens a module;
- `__pm.auto()` answers the current step;
- `__pm.where()` gives the place;
- `__pm.reset()` starts over, in every module.

```bash
python3 tools/inventory.py
```

Every visual value should be a setting in the appearance drawer. This check lists the values that are still fixed, and the count should not grow.

### The artifact

The course is also a private Claude artifact: https://claude.ai/artifact/QgRvmHUB4hhhy3M8ab9M2X. Its version `1797713996-7bb0` is this repository's first `index.html`, from before the Arithmology style. An artifact may not load a stylesheet, script or data from another site, so updating it with this page means shipping the style's files (`arithmology.css`, `eq.js`, `rhythm.js`, `forms.js`, `math.json` and the Arithmology Letters face) with the page as its own files. Before updating the artifact, check that the page says `const DEV = false;`.

The course it grew from, "Inventing mathematics", is kept untouched as its own artifact: https://claude.ai/artifact/M1E5oXURA5tsCJ7w5456jn.
