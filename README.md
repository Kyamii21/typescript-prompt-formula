# typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Kyamii21/typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Kyamii21/typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty on make.fun: a small program that writes out the reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot.

## Run it

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt` (929 characters). For a local
run without a mounted `/output`, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## The formula

> You are a senior TypeScript engineer. Build [APP] — [GOAL]. Stack: [STACK]. Rules: strict TypeScript only — no `any`, no `as` casts, no `@ts-ignore`, no `!`; every function declares its return type; every error path returns a typed Result or throws a named Error — never fail silently, never leave a TODO or stub. Tests first: write failing tests for [BEHAVIOURS], make them pass, keep them green; implement only what the tests require. Gate (non-negotiable): `npm run build`, `npm run lint`, `npm test` all pass with zero errors and zero warnings. Before you call it shipped and zero-bug: re-run all three from a clean checkout, paste their full output, and list each file you changed with one line on what it does. If any gate fails, fix it and re-run all three — never call it shipped on a red gate. Variants: [MINIMAL] drops tests for throwaway scripts; [STRICT] adds exhaustive switch checks and no unchecked array indexing.

The formula sets the agent's role, names concrete constraints (strict typing
with no escape hatches, explicit error handling, tests first, a build + lint +
test gate that is non-negotiable), gives the agent a verification loop with the
proof it must show before calling the app shipped, and stays reusable across
projects through placeholders (`[APP]`, `[GOAL]`, `[STACK]`, `[BEHAVIOURS]`)
and short variants (`[MINIMAL]`, `[STRICT]`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=noble-badger-70&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
