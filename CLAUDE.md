# Working on Protomath

The whole course is `index.html`. The curriculum is `curriculum/math-tech-tree.html`: its chapters are the modules, and its moves are each module's parts. The reading order is `ABCEDHFGIJKLMN`. The tree's text is design notes, not copy. Module A is the standard every other module is written to.

## The standard

- **One idea, one question.**
  - Let the reader experience the idea in a figure, then state the fact.
  - Break the fact into its smallest parts and make those the questions, simplest first.
  - The reader finds a pattern before being asked to prove it. Never presume schooling.
- **Answers and hints.**
  - Every answer is marked at once: a tick or a cross, then a reply.
  - The reply repeats the answer ("Yes.", "It cannot."), never "Right.".
  - A wrong reply opens with "No.". If the wrong choice was itself "No", it opens with "It is." or "It can.".
  - Every question has a hint. There are no typed answers, and nothing needs pen and paper.
- **Agreements before proofs.**
  - Each agreement is accepted, or accepted for now.
  - Definitions are kept apart from claims, and every step is justified.
  - A claim used before it is proved is recorded as owed, and paid later.
- **`RESTS`** lists what each proof uses. The close of each module and the foundations sheet are computed from it, so edit it whenever a proof changes.
- **Names come after the work**, with their history. Check every historical fact and quotation at its source, and list the sources in `SRC`.
- **Same words every time**: one term for one thing. A number "forms columns of four"; it is not put "in groups".
- **"Someone" and "you".** A flawed proposal the reader tests is made by "someone", never "an agent". In a game the reader plays, the reader is "you".

## Voice

- Write serious, connected sentences, as a compassionate person explaining to someone whose understanding they care about. No staccato fragments, no breezy phrasing.
- The reader is generic. Never mention the page itself, and never address one particular person or presume their background.
- Cut hard, and measure the length before and after (see Testing). Report every measure, not only the best.
- An unchosen number is a framed upright letter, never italics: `v('n')` in text, `svar()` in figures.
- A caption under a figure never repeats the text above it.

## Typography

- No indent is left empty. Every indented line carries a mark:
  - a ring, tick or cross for an option;
  - a dash for a reply;
  - a question mark for a hint;
  - a number for a step;
  - a disc for a method.
- Every vertical space is a fraction of one line of body text (`--u`):
  - 0.5 between paragraphs;
  - 0.75 between the blocks of a step;
  - 2 between steps;
  - 3 before a part.
- Ink rules appear only where a part, section or the bar opens. Hairlines appear only between the rows of real lists.
- Questions, options, replies and hints are at body size. Nothing moves while the page is read.
- Keep the look: the dark manuscript, EB Garamond and Jost, and the page's colours.

## Appearance

- Every visual value is a `:root` token with a row in `LOOK`.
- No style values go inline in markup or script. The geometry of SVG figures drawn by the script is exempt.
- After any style change, run `python3 tools/inventory.py`. The count of fixed values must not grow.
- Check that nothing changed at the defaults by diffing computed styles against the previous version.

## Testing

- **Never test at http://localhost:8765.** That address holds the reader's own progress.
  - Run `python3 tools/mkwalk.py` and test at http://127.0.0.1:8765/_walk.html.
  - Afterwards, clear its `pm-test.*` and `im-test.*` keys and delete `_walk.html`.
- **Walk every module to its close** with `__pm.auto()`.
  - Start from fresh progress, and try the modules in different orders: an agreement accepted in one module is carried into the others.
  - Look for console errors.
- **Check every figure at 1280, 390 and 320 pixels wide.** No text may be clipped or overlap.
  - When screenshots are not possible, measure instead: compare each `svg.stage` child's `getBBox()` with the svg's size.
- **Measure length** by walking every step, then counting the tokens in the `[id^="beat-"]` elements.
  - Prose leaves out figures (`figure.fg`), options and buttons.
  - Module A has 48 steps and 2,500 prose words without its close, 52 a step.
- **Judge the work against the author's own words.** The brief is audited turn by turn in `review/audit.md`. Read the text the page renders, and give the verdict yourself rather than asking whether the work meets the standard.

## The artifact

- Set `const DEV = false;` before updating the artifact.
- Say the artifact was created or updated, not "published".
- Never press "begin", or approve a storage prompt, on the hosted artifact: that writes the author's real progress.
