# Protomath reference

Files, saved progress, console commands and deployment.

[README](../README.md) · [Documentation](README.md) · [Guide](guide.md) · [Reference](reference.md)

## Files

| Path | What it holds |
| --- | --- |
| `index.html` | The whole course: the text and figures of every module, the map and the appearance drawer |
| `curriculum/math-tech-tree.html` | The curriculum: fourteen chapters, 76 moves and the design notes |
| `review/` | Screenshots from 18 and 19 December 2026, taken before the current style, and `audit.md`, a check of the work against the author's brief |
| `tools/mkwalk.py` | Builds the test copy, `_walk.html` |
| `tools/inventory.py` | Lists every fixed value left in the page's own style rules |
| `CLAUDE.md` | The standard every module is written to |

## Saved progress

Everything is kept in the browser's local storage under keys that begin with `protomath.`. The test copy uses `pm-test.` and `im-test.` instead, so a test never touches a reader's progress. Storage belongs to an address: `localhost:8765` and `127.0.0.1:8765` do not share it.

## Console commands

The test copy has developer commands that the live page does not.

| Command | What it does |
| --- | --- |
| `__pm.go('C')` | Open a module |
| `__pm.auto()` | Answer the current step |
| `__pm.where()` | Say which module and step is open |
| `__pm.state()` | Return the saved state |
| `__pm.reset()` | Start over, in every module |

## Style

The page takes its look from the [Porismo style](https://porismo.mikkokotila.com/style/): one stylesheet and three scripts, which draw every formula and keep what is drawn on the line grid. Every visual value of the page itself is a setting in the appearance drawer. `python3 tools/inventory.py` lists the values that are still fixed, and the count should not grow.

## Deployment

Every push to `main` deploys `index.html` and `favicon.ico` to [protomath.mikkokotila.com](https://protomath.mikkokotila.com/) through GitHub Actions. The [workflow](../.github/workflows/deploy.yml) then checks that the live course matches the commit.

The `production` environment holds the `CLOUDFLARE_ACCOUNT_ID` variable and the `CLOUDFLARE_API_TOKEN` secret. The token can deploy only the `protomath` Worker. The custom domain is managed separately in Cloudflare.

## The artifact

The course is also a private [Claude artifact](https://claude.ai/artifact/QgRvmHUB4hhhy3M8ab9M2X). Its version `1797713996-7bb0` is this repository's first `index.html`, from before the current style.

An artifact may not load a stylesheet, script or data from another site. To update it with this page, ship the style's files with it: `porismo.css`, `eq.js`, `rhythm.js`, `forms.js`, `math.json` and the Porismo Letters face. Check first that the page says `const DEV = false;`.

The course it grew from, "Inventing mathematics", is kept untouched as [its own artifact](https://claude.ai/artifact/M1E5oXURA5tsCJ7w5456jn).
