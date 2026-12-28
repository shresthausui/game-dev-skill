---
name: game-development
description: >
  Routes any game-development task to the right specialist skill and runs the
  project loop: detects the stack from manifests, bootstraps or adopts a game
  repo with persistent docs, plans one small task with acceptance criteria,
  implements it behind the project test gate, and hands off cleanly. Use to
  start a session, set up a new game, adopt an existing one, plan or implement
  any feature, or when unsure which game skill fits. Not for the specialist
  crafts themselves (planning, design, gameplay, UI, audio, QA...) — this
  skill routes to them, it does not replace them.
---

# Game Development — router and project loop

Use this skill first for game work. It detects the project, picks **at most
3 specialist skills + 1 engine adapter** for the current phase, then drives
one small, tested task at a time. Specialists own the craft; this skill owns
continuity (docs, rigor, handoff) so work survives fresh sessions.

## Dispatcher shape

Before acting, state the route in one block and follow it:

```text
USE: <skill> [, <skill>] [, <skill>]        (specialists for this phase only)
ENGINE: <detected engine/version | none (design-only) | unknown | custom>
ASK: <one blocking question, or empty>
DEFER: <later-phase work deliberately postponed>
```

Rules: load only what the step needs; read a specialist's references only when
its workflow calls for them; return here only when the task changes. Announce
the route in one line ("Using `input-and-controls` + Rust/Bevy adapter for the
dash input.").

## When to use

- Starting a session on a game repo; setting up a **new** game (bootstrap).
- **Adopting** an existing game (audit + reverse-document) without overwriting
  its working docs/conventions.
- Any task where you are unsure which specialist applies, or a multi-domain
  task (goals, scope, handoff).

**Not this skill:** writing a GDD (`game-design`), phasing a roadmap
(`game-planning`), coding rules (`gameplay-engineering`), or verifying a
build (`qa`). Route to them.

## Workflow

### 1. Detect the project profile (never assume the stack)

Evidence order: the file(s) of the subproject being discussed → repo docs →
manifests/lockfiles → source imports. In a monorepo the target subproject
wins over the first match.

Profile fields (fill from `docs/PROJECT_OVERVIEW.md`, `docs/ARCHITECTURE.md`,
`docs/CODING_RULES.md`, `docs/GAME_DESIGN.md` if present, else detect):
game name/genre/audience · engine + **pinned version** · language · platforms ·
input modes · run command · test gate · code root / test root · capture/window
title · **rigor: minimal | standard | full** (see §Rigor).

| Evidence in target | Stack guess — always confirm in manifests/docs |
| --- | --- |
| `Cargo.toml` + `bevy` dep | Rust/Bevy — read `references/adapters/rust-bevy.md` |
| `project.godot` | Godot 4.x (GDScript/C# by files present) |
| `Assets/` + `ProjectSettings/` | Unity (check `ProjectVersion.txt`) |
| `*.uproject` | Unreal |
| `package.json` (phaser/pixi/three imports) | Web engine(s) |
| `conf.lua` / `love.*`, pygame imports, `game.project`, `.rbxl` | LÖVE / pygame / Defold / Roblox |

Keep the pinned version; never apply newer-version APIs silently. If nothing
matches, treat it as a custom stack: map tasks to the project's own APIs and
record the gap in `## Version notes` of the specialist you use.

### 2. Load session context (read least, not most)

1. `AGENTS.md` (project root) → `docs/CURRENT_STATUS.md` → **only** the current
   roadmap section. Never assume prior conversation exists.
2. The one specialist skill for the task (+ its adapter reference).
3. Only source files the task touches. Prefer targeted search over full reads;
   refuse whole-file reads of huge design docs — read headings/ranges.
4. Restate task + acceptance criteria in 1–2 sentences before editing.

### 3. Route (table)

| Request shape | Start with | Add only if needed |
| --- | --- | --- |
| "Make me a game" / whole-game brief | `game-planning` (game-loop-lite workflow) | `game-design`, then specialists per phase |
| Plan a phase/feature, estimate, cut scope | `game-planning` | `game-design` for mechanics specs |
| GDD, balance, difficulty, levels | `game-design` | `gameplay-engineering` (numbers as data) |
| Rules/state/AI/camera/procgen code | `gameplay-engineering` | matching engine adapter |
| "Jump/move feels off", input devices, gestures | `input-and-controls` | `gameplay-animation-smoothness` for feel pass |
| Menus/HUD/screens/layout | `game-ui` | `gameplay-animation-smoothness` (transitions) |
| "Feels flat/weightless", juice, frame pacing | `gameplay-animation-smoothness` | `game-performance` if measured slow |
| Sounds/music/synth, mixing | `game-audio` | `gameplay-animation-smoothness` (sync beats) |
| Art style, sprites, asset pipeline | `game-art-assets` | `game-ui` for UI art |
| Save/settings/achievements/unlocks | `save-and-progression` | `gameplay-engineering` (state shape) |
| Verify, QA, bug hunt, "is it done?" | `qa` | specialist owning the defect |
| FPS drops, profiling | `game-performance` | `qa` (re-measure after fix) |
| Package, version, publish, changelog | `release-and-publishing` | `qa` (release gate) |
| Docs too verbose/confused | `doc-optimization` | — |

### 4. Bootstrap a new game / adopt an existing one

Read `references/BOOTSTRAP-ADOPT.md`. Bootstrap creates only missing docs from
`templates/` and stops after a verified toolchain check — it does not start
the game. Adopt audits what exists, gap-fills, and reverse-documents reality;
working user docs and `git` history are never overwritten to fit templates.

### 5. Implement one small task

1. Acceptance criteria first (from roadmap or agreed brief); ambiguous →
   route to `game-planning`/`game-design` before coding.
2. Smallest change in the correct layer; preserve working behaviour and user
   changes; no future features or unrelated refactors mid-task.
3. Rules stay testable/separate from rendering, UI, audio (layout pattern in
   `references/adapters/rust-bevy.md` example; every stack has an equivalent).
4. Run the **profile's** test gate (recorded commands; fall back to detection:
   Cargo `fmt/check/test`, npm/pnpm test+build, Godot headless, etc.). A task
   is not done on inspection alone — run it, exercise the changed behaviour.
5. Log → cause → smallest fix → re-verify loop for defects (full protocol in
   `qa` when verification itself is the task).

### 6. Hand off (every task, no exceptions)

Update `docs/CURRENT_STATUS.md` (task, gate results with counts, manual
verification done/blocked, modified files, blockers), roadmap status
(`[x]` verified / `[~]` implemented-but-unverified — never `[x]` on code
reading alone), `docs/progress/DECISIONS.md` only when a decision changed.
End with a copy-paste **next-session prompt**. Suggest small commits; never
destructive git operations without permission. Template:
`templates/SESSION_HANDOFF.md`.

## Rigor presets (adapted from CCGS/AGS)

One knob in the profile scales process weight; per-system overrides allowed.

| Rigor | Docs | QA evidence | Review | Use for |
| --- | --- | --- | --- | --- |
| `minimal` (default) | Brief + roadmap + status | Test gate + smoke of touched path | Self + checklist | Solo/jam/kid games, small tasks |
| `standard` | + system GDD sections | + scenario matrix for touched systems | One independent pass | Growing projects |
| `full` | + ADRs, traceability | + bot playtests, per-system gates | Independent/visual-critic review | Teams, commercial, long projects |

Raising rigor mid-project must be a recorded decision (`DECISIONS.md`), not drift.

## Collaborative protocol (light)

For design/plan forks: ask one round of questions with sensible defaults
("you pick" must work), present 2–4 options with trade-offs, show a draft,
get sign-off before writing specs. For ordinary implementation tasks inside
agreed criteria, just proceed — ceremony scales with rigor.

## Gotchas

- **Newer-version API advice:** upstream skill examples may target a newer
  engine than the project pins (known case: Bevy skill examples vs a 0.15
  project). Symptom: code that won't compile → cause: version drift → fix:
  check lockfile/manifest first, adapt, note it under `## Version notes`.
- **Monorepo wrong-target:** first manifest found is a different subproject →
  detect in the folder being discussed, not repo-wide.
- **Template overwrite:** bootstrap clobbers a working doc system → create
  only missing files; adopt audits first. Symptom: lost conventions.
- **Skill sprawl per task:** loading 6 specialists "just in case" → cap at
  3 + adapter; defer the rest explicitly.
- **Done-on-inspection:** marking `[x]` from reading code → gate + observed
  behaviour or `[~]`. Runtime-only failures (query conflicts, input gating)
  are invisible to unit tests — always smoke-run after wiring changes.
- **Started in a subfolder:** project config/skills above the subfolder may
  be skipped → work from repo root; if not, redirect there first.

## Version notes

- Last verified 2026-12-27 against OpenCode skill discovery
  (`.opencode/skills`, `.agents/skills`, `skills` config paths) and the
  Agent Skills format. Description limits: name ≤64 chars lowercase-hyphen,
  description ≤1024 chars; OpenCode does not hard-enforce, stay portable anyway.

## Supporting files

- `references/BOOTSTRAP-ADOPT.md` — new-game bootstrap and brownfield adopt workflows.
- `references/CONVENTIONS.md` — suite anatomy, detection table, rigor, evidence labels.
- `references/SKILL-AUTHORING.md` — how to add/change a skill in this suite (incl. evals).
- `references/adapters/rust-bevy.md` — Rust/Bevy adapter (written against Bevy 0.15 patterns; check your pin).
- `references/adapters/godot.md`, `unity.md`, `web.md`, `generic.md` — detection-first adapter stubs.
- `templates/` — AGENTS, PROJECT_OVERVIEW, GAME_DESIGN, ARCHITECTURE, CODING_RULES,
  DEVELOPMENT_ROADMAP, CURRENT_STATUS, DECISIONS, SESSION_HANDOFF (generalised).
- `scripts/validate_skills.py` — suite validator (also at repo `tools/`).

## Definition of done (router-level)

- [ ] Route stated (`USE/ENGINE/ASK/DEFER`), ≤3 specialists + 1 adapter loaded.
- [ ] Profile detected from evidence (incl. pinned version, rigor, test gate).
- [ ] Task done behind the gate, behaviour observed, docs/handoff updated.
