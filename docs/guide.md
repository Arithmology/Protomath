# Protomath guide

How a step works, what each module teaches and how to run your own copy.

[README](../README.md) · [Documentation](README.md) · [Guide](guide.md) · [Reference](reference.md)

## Find a task

| To | See |
| --- | --- |
| Know what a step asks of you | [What a step looks like](#what-a-step-looks-like) |
| See what the course covers | [The fourteen modules](#the-fourteen-modules) |
| Keep your place | [Progress](#progress) |
| Change how the page looks | [Appearance](#appearance) |
| Run your own copy | [Run it yourself](#run-it-yourself) |

## What a step looks like

Each step shows one idea and asks one question about it. You look at a figure, or move something in it, and select an answer. It is marked at once, and the reply says why.

<img src="figures/step.png" width="720" alt="The first step of Module A. Two sliders choose numbers, which are drawn as dots in pairs with their total, and a table records what each kind of pair gave.">

- A wrong answer is explained, because it shows where an intuition needs to change.
- Every question has a hint. Nothing has to be typed or worked out on paper.
- Names are given only after the ideas they name.
- The bar at the foot of the page counts the foundations you have accepted, the methods you have proved and what is still owed. Press **Foundations** to see what each result rests on.

## The fourteen modules

The modules are read in the order A, B, C, E, D, H, F, G, I, J, K, L, M, N. Press **Modules** at the top of the page for the map.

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

The [curriculum](../curriculum/math-tech-tree.html) holds the design notes behind this order. Its chapters are the modules, and its 76 moves are their parts.

## Progress

Your place and your settings are saved in the browser, under the address the page was opened from. Keep using the same address to keep the same progress. Clearing the site's data starts the course again.

## Appearance

Press **Appearance** at the top of the page to choose a dark or light ground and to change sizes, faces, colors and distances. Every change shows at once and is kept with your progress.

## Run it yourself

The course is one file, `index.html`, with no build step.

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Open `http://localhost:8765`. The page loads its stylesheet and three scripts from the [Porismo style](https://porismo.mikkokotila.com/style/), Noto Sans from Google Fonts and JuliaMono from jsDelivr, so it needs a network connection to look as designed.
