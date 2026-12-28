# game-dev-skills

General, reusable agent skills for game development — planning, design, gameplay
engineering, input, UI, animation/game-feel, audio, art/assets, saves/progression,
QA, performance, and release. Engine-agnostic: each skill detects the project
(engine, language, test gate) instead of assuming one stack.

Works with any agent that reads the open Agent Skills format (`SKILL.md`):
OpenCode, Claude Code, Codex, Cursor, Gemini CLI, and others.

## Catalog (14 skills)

| ID | Job |
| --- | --- |
| `game-development` | Router/dispatcher, session start, persistent-docs system, rigor presets, bootstrap/adopt, one-task loop, handoff |
| `game-planning` | Idea → brief → cut list → phased roadmap with acceptance criteria; prototype-fast, game-loop-lite, phase gates |
| `game-design` | One-page GDD + feature index, core loop, MDA/flow, balance tables, level design, genre cartridges |
| `gameplay-engineering` | Testable rules core vs thin adapters, state machines, AI/camera/procedural-gen references, seeded bot playtests |
| `input-and-controls` | Named actions, keyboard/mouse/touch/gamepad, buffering, repeat/ramp, gestures, rebinding, accessibility alternatives |
| `game-ui` | HUD/menus/overlays, theme tokens, responsive + safe-area layout, focus/gamepad navigation, no fake buttons |
| `gameplay-animation-smoothness` | Motion/juice/frame-pacing audit and polish for any genre, feedback tiers, reduced motion |
| `game-audio` | Event-driven SFX/music, synth-vs-assets, sound bible, buses/mixing, throttling, mute accessibility |
| `game-art-assets` | Style bible, placeholder-first pipeline, procedural-vs-authored, licensing/provenance, perf budgets |
| `save-and-progression` | Versioned corrupt-tolerant saves, settings/best scores, slots/autosave, achievements/unlocks/economy hooks |
| `qa` | Evidence-based verification: test gate by project profile, acceptance mapping, runtime smoke, bot playtests, severity reports |
| `game-performance` | Measure-first profiling, frame budgets, CPU/GPU triage, pooling/batching, platform scaling |
| `release-and-publishing` | Versioning, build matrix, packaging/signing, store checklists (Steam/itch/desktop/mobile/web), changelog/hotfix |
| `doc-optimization` | Compress/restructure project Markdown without losing meaning |

## Install into a game repo

### Option A — zero-copy (OpenCode `skills` config, recommended)

In the game repo's `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/Documents/game-dev-skills/skills"]
}
```

Adjust the path to wherever you cloned this repo. Edits here apply immediately.

### Option B — copy or symlink (any agent)

```sh
python3 install.py --target /path/to/your-game          # copy into .opencode/skills/
python3 install.py --target /path/to/your-game --mode symlink
python3 install.py --global                              # ~/.config/opencode/skills/
python3 install.py --target /path/to/your-game --dry-run # preview only
```

The installer refuses to overwrite differing existing skill folders unless you
pass `--force`. For Claude Code use `--agent claude` (installs to `.claude/skills/`),
for generic Agent-Skills hosts use `--agent agents` (`.agents/skills/`).

### Triggering

Add this line to the game repo's `AGENTS.md` (or `CLAUDE.md`/`GEMINI.md`):

```text
For any game-development task, load the `game-development` skill first and follow the
specialist skill it routes to. Skills live in game-dev-skills; project specifics are
in this repo's docs/ (PROJECT_OVERVIEW, ARCHITECTURE, CODING_RULES, CURRENT_STATUS).
```

You never need to name a specialist skill — describe the job ("my jump feels floaty",
"plan Phase 4", "add a corrupt-proof save") and routing picks ≤3 specialists + 1
engine adapter for the phase.

## First run in a new/existing game

1. Ask the agent to load `game-development` and **bootstrap** (new game) or **adopt**
   (existing game: audit current docs/code, reverse-document gaps — never overwrite
   working docs to fit templates).
2. It detects the stack from manifests/lockfiles, fills the project profile
   (including `rigor: minimal|standard|full`), and creates missing docs from
   `skills/game-development/templates/`.
3. Plan with `game-planning` → design with `game-design` → build one small task at
   a time → verify with `qa`.

## Repo layout

```text
skills/<id>/SKILL.md        # the skill (frontmatter name + description, body)
skills/<id>/references/     # depth loaded on demand (one level from SKILL.md)
skills/<id>/templates/      # copy-and-fill project artifacts
skills/<id>/scripts/        # deterministic helpers where a skill owns them
evals/triggers.json         # routing evals: should-trigger + near-miss prompts
tools/validate-skills.py    # suite validator (frontmatter, size, links, catalog)
install.py                  # copy/symlink/global installer
NOTICE.md                   # upstream sources and licenses adapted from
```

## Validating this repo

```sh
python3 tools/validate-skills.py --strict
python3 -m json.tool evals/triggers.json > /dev/null
```

## Credits / license

Original text in this repo: MIT (see `LICENSE`). Where patterns were adapted from
public suites, `NOTICE.md` records the source and license; keep those notices when
redistributing. Game names/trademarks mentioned in examples belong to their owners;
no assets, art, or game content from any upstream project is included.
