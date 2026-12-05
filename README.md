# ghw-open-source-adventure

A tiny terminal **choose-your-own-adventure** about making a first open source contribution.
Built for MLH Global Hack Week: Open Source Week (Dec 4–10, 2026).

```bash
python -m adventure     # play
python -m pytest -q     # run the tests (pip install pytest)
```

The story is plain data in [`adventure/story.py`](adventure/story.py); the engine in
[`adventure/engine.py`](adventure/engine.py) is ~40 lines. `validate()` catches dangling links
and unreachable chapters, so adding a branch is safe.

## Add a chapter
1. Add a node to `STORY` (text + `{choice: next_node}`).
2. Point an existing choice at it.
3. `python -m pytest -q` — the consistency test fails if you break the graph.

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed MIT.

## How this was made (honest provenance)
The initial scaffold (engine, story, tests, repo-health files) was written locally by Grok Bot for Febin Francis.
Anything described in a PR or commit as "built with GitHub Copilot" is only true for changes
Febin actually made with Copilot himself.
