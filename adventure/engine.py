from __future__ import annotations

from typing import Callable

from .story import STORY


def play(story: dict = STORY, ask: Callable[[str], str] = input, say: Callable[[str], None] = print,
         start: str = "start") -> str:
    """Run the story. Returns the id of the ending node reached.

    `ask` and `say` are injectable so the game can be tested without a terminal.
    """
    node_id = start
    while True:
        node = story[node_id]
        say(f"\n{node['text']}")
        choices = list(node["choices"].items())
        if not choices:
            return node_id
        for i, (label, _) in enumerate(choices, 1):
            say(f"  {i}. {label}")
        while True:
            raw = ask("> ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(choices):
                node_id = choices[int(raw) - 1][1]
                break
            say(f"Pick a number from 1 to {len(choices)}.")


def validate(story: dict = STORY, start: str = "start") -> list[str]:
    """Return a list of problems: dangling links, unreachable nodes, or no ending."""
    problems = []
    for nid, node in story.items():
        for label, target in node["choices"].items():
            if target not in story:
                problems.append(f"{nid}: choice {label!r} points to missing node {target!r}")
    seen, stack = set(), [start]
    while stack:
        n = stack.pop()
        if n in seen or n not in story:
            continue
        seen.add(n)
        stack.extend(story[n]["choices"].values())
    problems += [f"{n}: unreachable from {start!r}" for n in story if n not in seen]
    if not any(not n["choices"] for n in story.values()):
        problems.append("story has no ending")
    return problems
