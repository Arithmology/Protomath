These are the rules for working on Protomath. The whole course is `index.html`. The curriculum is `curriculum/math-tech-tree.html`: its chapters are the modules, and its moves are each module's parts. The reading order is `ABCEDHFGIJKLMN`. The tree's text is design notes, not copy. Module A is the standard every other module is written to.

### The standard

- **One idea, one question.**
  - Let the reader experience the idea in a figure, then state the fact.
  - Break the fact into its smallest parts and make those the questions, simplest first.
  - The reader finds a pattern before being asked to prove it. Never presume schooling.
- **Answers and hints.**
  - Every answer is marked at once: a disc or a struck ring, then a reply.
  - The reply repeats the answer ("Yes.", "It cannot."), never "Right.".
  - A wrong reply opens with "No.". If the wrong choice was itself a no ("No", "No, since …", "Not necessarily", "None", "Only …"), it opens with what is true instead: "It is.", "It can.", "They do.", "There is.", "One is.".
  - Every question has a hint. There are no typed answers, and nothing needs pen and paper.
  - The page sets the answers of a question in an order drawn from its id, so the place of an answer says nothing about whether it is right. Write them in any order.
- **Agreements before proofs.**
  - Each agreement is accepted, or accepted for now.
  - Definitions are kept apart from claims, and every step is justified.
  - A claim used before it is proved is recorded as owed, and paid later.
- **`RESTS`** lists what each proof uses. The close of each module and the foundations sheet are computed from it, so edit it whenever a proof changes.
- **Names come after the work**, with their history. Check every historical fact and quotation at its source, and list the sources in `SRC`.
- **Same words every time**: one term for one thing. A number "forms columns of four"; it is not put "in groups". The reader "selects" a thing in a drawing and "presses" a button or a handle; nobody "taps".
- **"Someone" and "you".** A flawed proposal the reader tests is made by "someone", never "an agent". In a game the reader plays, the reader is "you".

### Voice

- Write serious, connected sentences, as a compassionate person explaining to someone whose understanding they care about. No staccato fragments, no breezy phrasing.
- The reader is generic. Never mention the page itself, and never address one particular person or presume their background.
- Cut hard, and measure the length before and after (see Testing). Report every measure, not only the best.
- A caption under a figure never repeats the text above it.

### The style

The look is the Arithmology style, https://arithmology.mikkokotila.com/style/, whose source is the repository Arithmology/website. The page links its stylesheet and scripts rather than copying them. Where the style has a rule, it wins over this file; read its four pages (colour, type, equations, spacing) before any change to the look.

- **One size.** Everything is set at the reading size, `--read`. What matters less is never made smaller: it recedes through the tones focus, near, far and faint. Focus carries what is read, near what is read in passing, far a label, a value or a single word. Faint carries no words, so a button that cannot be pressed keeps its words at far and loses its line.
- **Weight and slope.** Noto Sans at 400. A term is set in 500 only where it is defined (`dfn`, `dt`, an agreement's name in its block). Italic marks an unknown and nothing else; titles are upright.
- **Colour.** Three hues, bound to the first, second and third thing the course introduces: `--c0` to the dot left over (the 1, and `r` in module C), `--c1` to `a`, `--c2` to `b`. A colour follows its thing through words, formula and figure. Only things are coloured: status is drawn with the style's marks, never coloured. What recedes takes its hue at the same depth, so a letter in near text is `--c1n`.
- **Formulas.** Every formula is TeX, drawn by the style's `eq.js` through `forms.js`: `v('n')` for a letter, `m()` for a formula in a line of words, `md()` for a formula on its own line, `svar()` for a letter in a figure, `fr(a, b)` for a fraction, and `upr('P')` for a letter that names an operation, such as P for a probability, which stays upright. A formula on its own takes the first Modulor size (`data-size="27"`) and breaks to fit. In a line of words a fraction takes a slash, and a formula may break after a relation, as TeX breaks one.
- **Figures** are lining: proportional in a line, tabular in a column. Code is JuliaMono on the same x-height.
- **Case.** Buttons in sentence case, status words in lowercase, the items of the running head and the bar capitalised.
- **Space.** Every distance is a whole number of lines, `--L`: blocks one line apart, sections three (`--sec`), parts seven (`--part`). A figure, a display or a plane carries `.ink` and stands a block's gap from the text round it, measured between ink; `rhythm.js` puts what follows back on the grid. A plane holds its text `--pin` from its edges; a field is `--field` tall with the inner margin `--r`.
- **Lines** are drawn only where they mean something: `--w` for construction (`.thin`), `--wd` for data (`.link`, such as a line from a number to the answer a rule gives it), `--wf` for focus (`.link.on`, the line being followed). No shadows.
- **Marks.** No indent is left empty. Every indented line carries a mark: an open ring for an option, a disc once it is chosen, a struck ring once it is ruled out, a dash for a reply, a question mark for a hint, a number for a step.
- **Nothing moves** while the page is read.

### Appearance

- Every visual value is a `:root` token with a row in `LOOK`, which the drawer behind the running head's "Appearance" sets.
- No style values go inline in markup or script. The geometry of SVG figures drawn by the script is exempt.
- After any style change, run `python3 tools/inventory.py`. The count of fixed values must not grow.
- Check that nothing changed at the defaults by diffing computed styles against the previous version.

### Testing

- **Never test at http://localhost:8765.** That address holds the reader's own progress.
  - Run `python3 tools/mkwalk.py` and test at http://127.0.0.1:8765/_walk.html.
  - Afterwards, clear its `pm-test.*` and `im-test.*` keys and delete `_walk.html`.
- **Walk every module to its close** with `__pm.auto()`.
  - Start from fresh progress, and try the modules in different orders: an agreement accepted in one module is carried into the others. `__pm.reset()` clears every module, not only the one open.
  - Look for console errors.
- **Check every figure at 1280, 390 and 320 pixels wide.** No text may be clipped or overlap, and the page may not scroll sideways. A slider keeps its label on one line and its value beside it; a row of numbers that reads as lines stands a whole line apart.
  - When screenshots are not possible, measure instead: compare each `svg.stage` child's `getBBox()` with the svg's size.
- **Measure length** by walking every step, then counting the tokens in the `[id^="beat-"]` elements.
  - Prose leaves out figures (`figure.fg`), options and buttons.
  - Module A has 48 steps and 2,416 prose words without its close, 50 a step.
- **Judge the work against the author's own words.** The brief is audited turn by turn in `review/audit.md`. Read the text the page renders, and give the verdict yourself rather than asking whether the work meets the standard.

### The artifact

- Set `const DEV = false;` before updating the artifact.
- An artifact cannot load the style from arithmology.mikkokotila.com: ship its files with the page.
- Say the artifact was created or updated, not "published".
- Never press "begin", or approve a storage prompt, on the hosted artifact: that writes the author's real progress.
