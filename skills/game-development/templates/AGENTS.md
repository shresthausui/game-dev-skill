# Agent Instructions

This project is managed through documentation so work can continue in fresh AI sessions.

## Start every session

1. Read `docs/CURRENT_STATUS.md`.
2. Read only the current section of `docs/DEVELOPMENT_ROADMAP.md`.
3. Inspect only files relevant to the current task.
4. Do not assume prior conversation history.

## Work rules

- Implement one task at a time from the roadmap.
- Preserve existing working behavior and user changes.
- Do not add future features or unrelated refactoring.
- Keep game logic, rendering, UI, and audio separate.
- Follow `docs/CODING_RULES.md`.

## Before finishing

- Run the project test gate recorded in `docs/ARCHITECTURE.md` (## Project profile) — e.g. build/check/test commands for the detected stack.
- Do not mark untested work complete.
- Update `docs/CURRENT_STATUS.md`, roadmap status, and `docs/progress/DECISIONS.md` when decisions change.
- Record modified files, test results, blockers, and the next session prompt.
- Prefer small, meaningful commits. Never perform destructive git operations without permission.
