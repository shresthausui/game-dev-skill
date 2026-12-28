# Bootstrap (new game) and Adopt (existing game)

Contents: Bootstrap · Adopt · Toolchain verification · Profile record

## Bootstrap — new/empty project

1. Inspect the directory first. Note any existing files (README, manifests,
   `.git`) — create nothing that collides.
2. Ask one round only: genre + core-loop sketch, audience, target platform(s),
   engine preference (or "you pick"), rigor. Defaults must let "you pick" work.
3. Create **only missing** docs from `../templates/`:
   `AGENTS.md`, `docs/PROJECT_OVERVIEW.md`, `docs/GAME_DESIGN.md` (stub),
   `docs/ARCHITECTURE.md`, `docs/CODING_RULES.md`,
   `docs/DEVELOPMENT_ROADMAP.md`, `docs/CURRENT_STATUS.md`,
   `docs/progress/DECISIONS.md`. Adapt every template to the detected/asked
   stack — delete template examples that don't apply (e.g. Rust-only rows in
   a Godot project).
4. Record the profile in `PROJECT_OVERVIEW.md`/`ARCHITECTURE.md`: engine +
   pinned version, language, run command, test gate, code/test roots, rigor.
5. Verify the toolchain: run the detected build/check/test commands (or the
   engine's headless open). Record exact results or the exact blocker in
   `CURRENT_STATUS.md`. **Stop after bootstrap** unless implementation was asked.
6. Suggest the next step via `game-planning` (brief → prototype-fast or roadmap).

## Adopt — existing project (brownfield)

Goal: make the project legible to future sessions without changing the game.

1. **Audit read-only first:** `git status`/recent log, manifests + lockfiles
   (pinned versions), source layout, existing docs/AGENTS, test setup, how it
   actually runs. Note working conventions — they outrank templates.
2. **Reverse-document:** write/fill `PROJECT_OVERVIEW`, `ARCHITECTURE`,
   `GAME_DESIGN`, `CODING_RULES` from observed reality (mark unknowns as
   `UNKNOWN — verify`, never invent). Map existing modules to the
   rules/adapters/presentation separation; flag violations as backlog tasks,
   don't refactor during adopt.
3. Create only missing session docs (`CURRENT_STATUS`, roadmap current phase,
   `DECISIONS` seed with an "adopted <date>, baseline <commit>" row).
4. Fill the profile (engine/version, run/test commands, roots, rigor —
   default `minimal`, propose raising only with evidence).
5. Run the existing test gate; record baseline results (counts, known warnings).
6. Hand off with: baseline commit, what's documented vs unknown, first
   recommended small task (via `game-planning` if the roadmap is empty/vague).

Never: overwrite user docs to fit templates, rename/move source during adopt,
or claim behaviours that were only read in code as verified.

## Toolchain verification by stack (fall back to recorded profile commands)

| Stack | Verify |
| --- | --- |
| Rust/Cargo | `cargo fmt --check && cargo check && cargo test` |
| Node/web | install (per lockfile) → typecheck/lint/test/build scripts from `package.json` |
| Godot | `godot --headless --import` then `--headless --check-only`/test scene where configured |
| Unity | batchmode compile + EditMode tests via CLI if licensed/available; else record blocker |
| Python (pygame/LÖVE-like) | `python -m compileall` / engine headless run + unit tests |

A missing toolchain is a recorded BLOCKER, not a pass. Do not mark bootstrap
or any task complete on unavailable verification.

## Profile record (canonical home: existing docs, no new file)

Put in `docs/ARCHITECTURE.md` a `## Project profile` block:

```markdown
## Project profile
- Game / genre / audience:
- Engine + pinned version:            (source: manifest/lockfile path)
- Language:
- Platforms:
- Input modes:
- Run command:
- Test gate:
- Code root / test root:
- Window/app title (for capture):
- Rigor: minimal|standard|full  (+ per-system overrides)
```

Skills read this block first; detection only fills gaps.
