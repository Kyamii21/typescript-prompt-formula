#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot.
The program writes exactly one text to /output/entry.txt.
"""

import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] — [GOAL]. "
    "Stack: [STACK]. "
    "Rules: strict TypeScript only — no `any`, no `as` casts, "
    "no `@ts-ignore`, no `!`; every function declares its return type; "
    "every error path returns a typed Result or throws a named Error — "
    "never fail silently, never leave a TODO or stub. "
    "Tests first: write failing tests for [BEHAVIOURS], make them pass, "
    "keep them green; implement only what the tests require. "
    "Gate (non-negotiable): `npm run build`, `npm run lint`, `npm test` "
    "all pass with zero errors and zero warnings. "
    "Before you call it shipped and zero-bug: re-run all three from a clean checkout, "
    "paste their full output, and list each file you changed with one "
    "line on what it does. If any gate fails, fix it and re-run all "
    "three — never call it shipped on a red gate. "
    "Variants: [MINIMAL] drops tests for throwaway scripts; [STRICT] "
    "adds exhaustive switch checks and no unchecked array indexing."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {entry_path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
