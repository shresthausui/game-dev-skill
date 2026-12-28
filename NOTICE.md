# NOTICE — upstream sources adapted

This suite was curated in 2026 from public, permissively-licensed skill collections.
Content was rewritten into this repo's format rather than copied wholesale; the
sources below informed structure, workflows, checklists, and evals practice.
Keep this file when redistributing.

| Source | License | What was adapted |
| --- | --- | --- |
| gamedev-skills/awesome-gamedev-agent-skills | Apache-2.0 | Router concept (detect engine from project files, keep pinned version), skill-authoring standard (name/description rules, `## Gotchas`, `## Version notes`, one-level references), validator + trigger-eval practice, discipline boundaries (game-feel/input/camera/UI/audio/save/performance definitions), workflow ideas (`prototype-fast`, one-page game-docs + feature index, publishing checklists) |
| Donchitos/Claude-Code-Game-Studios (and OpenCode ports by jrialland, M1dwix, TraftG, Cipher-85) | MIT | Rigor presets (`minimal/standard/full` over doc/QA/review depth, per-system overrides), collaborative protocol, one-page brief → playable prototype flow, phase gates, brownfield `reverse-document` / `project-stage-detect` workflows, `skill-test`/`skill-improve` testing-the-framework loop, MDA/flow design framing |
| jammyfu/open-game-skills | MIT | Dispatcher output shape (`USE/ENGINE/ASK/DEFER`, ≤3 specialists + 1 engine adapter per phase), evidence labelling (debug/seeded ≠ natural play), normal/boundary/adversarial eval-case idea, generated-catalog discipline |
| BoyinGlasses/Agents-Game-Studio (CCGS lineage) | MIT | `FAIL > NOT ASSESSED > PASS` gate ranking, independent visual-critic pass, seeded deterministic balance checks, style-bible/sound-bible locks, genre cartridges as conditional references, session-recovery minimalism |
| Anthropic — skill authoring best practices; agentskills.io specification | — (docs) | Concise-is-key, degrees of freedom, progressive disclosure (metadata → SKILL.md → bundled resources), eval-driven authoring (baseline → scenarios → iterate), description writing rules |
| This project lineage (BLOCKY ADVENTURE, Rust/Bevy) | MIT (own work) | Persistent-docs session system and templates (via the author's global `rust-game-development` skill), evidence-based QA workflow, animation-smoothness rubric — generalised from Bevy-specific originals; worked examples retained under `references/examples-blocky.md` |

No code, art, audio, level data, or other game content from any upstream project is
included. Engine/version facts were re-verified against each project's own manifests
where used (e.g. a Bevy adapter written for a newer Bevy than the target project pins
must be adjusted and flagged in `## Version notes` — version traps are documented,
not hidden).
