# Protomath

Protomath is a first course in mathematical proof, one question at a time, for adults who are at home with numbers but have never been shown how a mathematical statement is proved.

## Why Protomath?

Most introductions to proof begin where school left off, with notation and a list of techniques. A reader who has only arithmetic soon has nothing to hold on to. Protomath presumes nothing else. It is for adults who want to find a pattern, doubt it and then settle it.

A textbook states a theorem and proves it for you. Here the reader meets each idea in a figure that can be moved, finds the pattern first, and builds the proof by answering questions that are marked at once. Every agreement a proof rests on is accepted openly, and anything used before it is proved is recorded as owed and paid later.

**What it leaves out.** There are no typed answers, no accounts and no exercises for pen and paper. Protomath is one path through fourteen modules, not a reference to look things up in.

## Demonstration

Why is a sum of two odd numbers always even? Draw each number as dots in pairs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/demonstration-night.svg">
  <img src="docs/figures/demonstration-paper.svg" width="480" alt="The numbers from 1 to 14 drawn as dots in pairs. Every odd number has one dot left over.">
</picture>

An odd number always leaves one dot over. Put two odd numbers together and the two left over make a pair, so nothing is left. This is one of the three claims the course opens with. [Try it](https://protomath.mikkokotila.com/), or see [how the page looks](docs/guide.md#what-a-step-looks-like).

## Status

- **Version.** No numbered versions. The [live course](https://protomath.mikkokotila.com/) is always the latest `main`.
- **Maturity.** Complete: all fourteen modules are written, and revision continues.
- **Platforms.** Current desktop and phone browsers, from 320 pixels wide.
- **Maintainer.** [Mikko Kotila](https://github.com/mikkokotila), as part of [Porismo](https://github.com/Porismo).
- **Changes.** See the [changelog](CHANGELOG.md).

## Install

There is nothing to install. The course runs in the browser at [protomath.mikkokotila.com](https://protomath.mikkokotila.com/).

To run your own copy you need Git and Python 3. The page loads its style and fonts from the network.

```sh
git clone https://github.com/Porismo/Protomath.git
cd Protomath
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open `http://localhost:8765`.

## Quickstart

1. Open [the course](https://protomath.mikkokotila.com/) and press **Begin module A**.
2. Answer the first question by looking at the figure. The reply tells you at once whether it holds, and why.
3. Close the page whenever you like. Your place is kept in this browser, under the address you used.

## Usage

| To | Do this |
| --- | --- |
| Get unstuck | Open the hint, which every question has |
| Move to another module | Press **Modules** at the top of the page |
| See what a proof rests on | Press **Foundations** in the bar at the foot of the page |
| Change size, color or spacing | Press **Appearance** at the top of the page |

The modules are read in the order A, B, C, E, D, H, F, G, I, J, K, L, M, N. [What each one teaches](docs/guide.md#the-fourteen-modules) is in the guide.

**Full documentation:** [Guide](docs/guide.md) · [Reference](docs/reference.md) · [All pages](docs/README.md)

## Help

- **Questions.** Ask in [GitHub Issues](https://github.com/Porismo/Protomath/issues).
- **Bugs.** [Open an issue](https://github.com/Porismo/Protomath/issues/new) with the module, the question, your browser and what you saw.
- **Security.** [Write to the maintainer privately](https://mikkokotila.com/contact/). Keep sensitive details out of public issues.

## Contributing

Contributions are welcome. A place where the reasoning lost you is the most useful thing you can report. The [contribution guide](CONTRIBUTING.md) covers the checks to run before you open a pull request.

## License

[MIT License](LICENSE) © 2026 Mikko Kotila.

The typefaces embedded in the [curriculum map](curriculum/math-tech-tree.html) keep their own SIL Open Font License.

## Citation

If you use Protomath in your research, please cite it. Both forms mirror [CITATION.cff](CITATION.cff), which also feeds **Cite this repository** on GitHub. There is no DOI yet.

Kotila, M. (2026). Protomath [Computer software]. https://github.com/Porismo/Protomath

```bibtex
@software{Kotila_Protomath_2026,
  author = {Kotila, Mikko},
  license = {MIT},
  month = dec,
  title = {{Protomath}},
  url = {https://github.com/Porismo/Protomath},
  year = {2026}
}
```
