Protomath is a first course in mathematical proof for adults who know arithmetic. It works through definitions, agreements and proofs one question at a time, with dot and line figures the reader moves, on a page set in the Arithmology style.

The course follows a curriculum of fourteen modules, the tech tree in `curriculum/`. All fourteen are written, in the reading order A, B, C, E, D, H, F, G, I, J, K, L, M, N:

- **Module A, make pairs.** Facts about even and odd numbers, proved from agreements the reader accepts.
- **Module B, beat a list.** There is no largest whole number, and the primes never run out.
- **Module C, send less.** The shortest message for a game about sums, by way of remainders and Gauss's congruences.
- **Module E, change the draw.** How much a message tells when the number is drawn by chance: surprise counted in halvings, questions that halve, and messages of different lengths that can still be read without gaps.
- **Module D, read a promise.** What ‘every’, ‘some’, ‘not’ and ‘if’ promise, and what it takes to keep or break each kind, as far as sets and functions.
- **Module H, compare shares.** Shares of a whole written with two counts, found equal, added and taken of one another by cutting the whole into equal pieces; then the chances of a fair draw, and the averages they weight, as far as the average surprise of a draw.
- **Module F, move on the grid.** An address for every square, counted from an agreed corner; steps past zero to the negative numbers, where subtracting a move is adding its opposite; moves as pairs of changes that can be made from any square; and the shortest walk between two squares.
- **Module G, test a shortcut.** When one answer stored under each label serves every case with that label; how the answers are then read from the labels, and when a case can be recovered from its own; and how little a machine that counts must remember.
- **Module I, turn the board.** The quarter turns of a square board, which combine as the remainders of Module C do; matching two collections so that they combine alike; regrouping and the order of two; and the rules of a group, from which striking out follows in every group.
- **Module J, go on forever.** The messages of each length, counted by doubling; a message for every whole number, though no one length holds them all; lists with a first turn and no last, which can hold every count and every message; and the diagonal row, which no list of endless rows holds.
- **Module K, read one mark.** The chances of a draw once news has ruled some tickets out, which are the chance of both divided by the chance of the news; the surprise still to come once one mark of a message is known; a label that leaves no surprise to come, and the table it gives, right only for what the draw can give; and what the first mark tells, the fall it makes in the average surprise.
- **Module L, transform a point.** Moves of the board resized by fractions and turned round by a minus sign; every move made in exactly one way from two arrows, a step to the right and a step up; rules that keep sums and scalar multiples, fixed by where they send the two arrows, so that a quarter turn is a table of four numbers; and when such a rule can be undone: exactly when it sends no move but (0, 0) to (0, 0).
- **Module M, control the error.** Readings that miss a true value by at most a given amount; a collection of fractions with a least ceiling and no largest member; the side of a square that covers two, which no fraction measures; the agreement that the line has no gaps, so that steps of any size pass every number; lists that come as close as is asked to a number, with every ‘every’ and ‘some’ in its order; and the speed of a falling stone at an instant, the number its average speeds come as close as is asked to.
- **Module N, compare two signals.** A mark that leaves five of eight tickets, which no whole number of halvings measures; draws repeated, each ticket put back, so that the halvings of many draws can be counted; the surprise of any message as the least ceiling of the fractions, halvings over draws, that pass for it, which is the binary logarithm; bounds from below for the surprise still to come once a mark is known; and what each of two first marks tells about the remainder, which depends on what is asked.

### Run it

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open http://localhost:8765. The course is one file, `index.html`, with no build step.

It takes its look from the Arithmology style at https://arithmology.mikkokotila.com/style/: one stylesheet and three scripts, which draw every formula and keep what is drawn on the line grid. The stylesheet in turn loads Noto Sans from Google Fonts and JuliaMono from jsDelivr, so the page needs a network connection to look as designed.

The reader's progress and appearance settings are saved in the browser, under the address the page was opened from. Keep opening it at http://localhost:8765 to keep the same progress.

### Production

Every push to `main` deploys `index.html` and `favicon.ico` to [protomath.mikkokotila.com](https://protomath.mikkokotila.com/) through GitHub Actions. The workflow checks that the live course matches the commit.

The `production` environment holds the `CLOUDFLARE_ACCOUNT_ID` variable and the `CLOUDFLARE_API_TOKEN` secret. The token can deploy only the `protomath` Worker. Cloudflare manages the custom domain separately.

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
