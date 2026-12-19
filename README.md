# Protomath

A first course in mathematical proof for adults who know arithmetic. It works through definitions, agreements and proofs one question at a time, with dot and line figures the reader moves, on a page set like a printed book.

The course follows a curriculum of fourteen modules, the tech tree in `curriculum/`. Three are written:

- **Module A, make pairs.** Facts about even and odd numbers, proved from agreements the reader accepts.
- **Module B, beat a list.** There is no largest whole number, and the primes never run out.
- **Module C, send less.** The shortest message for a game about sums, by way of remainders and Gauss's congruences.

## Run it

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open http://localhost:8765. The course is one file, `index.html`, with no build step. The only thing it loads from elsewhere is its two typefaces, EB Garamond and Jost, from Google Fonts.

The reader's progress and appearance settings are saved in the browser, under the address the page was opened from. Keep opening it at http://localhost:8765 to keep the same progress.

## Files

- `index.html`: the whole course. That means the text and figures of every module, the course map, and the appearance drawer behind the menu.
- `curriculum/math-tech-tree.html`: the curriculum, with fourteen chapters, 76 moves and the design notes. Each chapter is a module, and each move is a part of it.
- `review/`: screenshots taken for review on 18 and 19 December 2026, and `audit.md`, a check of the first module against every turn of the author's brief.
- `tools/mkwalk.py`: builds the test copy described below.
- `tools/inventory.py`: lists every fixed value left in the page's own style rules.
- `CLAUDE.md`: the standard every module is written to, and how to test a change.

## Test a change

```bash
python3 tools/mkwalk.py
```

This builds `_walk.html`, which git ignores. It has the developer hooks on, and storage keys of its own, so a test never touches saved progress. Open it at http://127.0.0.1:8765/_walk.html, a different address with its own storage. Drive it from the browser console:
- `__pm.go('C')` opens a module;
- `__pm.auto()` answers the current step;
- `__pm.where()` gives the place;
- `__pm.reset()` starts over.

```bash
python3 tools/inventory.py
```

Every visual value should be a setting in the appearance drawer. This check lists the values that are still fixed, and the count should not grow.

## The artifact

The course is also a private Claude artifact: https://claude.ai/artifact/QgRvmHUB4hhhy3M8ab9M2X. Its version `1797713996-7bb0` is this repository's first `index.html`. Before updating the artifact, check that the page says `const DEV = false;`.

The course it grew from, "Inventing mathematics", is kept untouched as its own artifact: https://claude.ai/artifact/M1E5oXURA5tsCJ7w5456jn.
