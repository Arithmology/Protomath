# Contributing to Protomath

The most useful report is a step where a careful reader is lost, misled or marked wrong for a sound answer.

[README](README.md) · [Documentation](docs/README.md) · [Changelog](CHANGELOG.md)

## Report a problem

[Open an issue](https://github.com/Porismo/Protomath/issues/new) with the module, the question, your browser and what you saw. Report security issues [privately](https://mikkokotila.com/contact/).

## Propose a change

1. Follow the [installation instructions](README.md#install) and create a branch from the latest `main`.
2. Keep the change focused on one result. [CLAUDE.md](CLAUDE.md) is the standard every module is written to, for people as well as agents. Module A is the model.
3. Run the [checks](#checks) and note which ones you ran.
4. Open a pull request with a [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) title. Say what changed and how you checked it. Add a line to the [changelog](CHANGELOG.md) if a reader would notice the change.

## Checks

Build the test copy and open it at the address below. It keeps its own progress, so a test never touches a reader's.

```sh
python3 tools/mkwalk.py
python3 -m http.server 8765 --bind 127.0.0.1
```

1. Open `http://127.0.0.1:8765/_walk.html`. Do not test at `localhost`, which holds your own progress.
2. In the console, walk every module to its close with `__pm.auto()`, starting from `__pm.reset()`. There should be no console errors.
3. Look at every figure you changed at 1280, 390 and 320 pixels wide. No text may be clipped or overlap.
4. After a change to the style, run `python3 tools/inventory.py`. The number of fixed values must not grow.
5. Clear the `pm-test.*` and `im-test.*` keys and delete `_walk.html`.

The [reference](docs/reference.md#console-commands) lists the console commands.
