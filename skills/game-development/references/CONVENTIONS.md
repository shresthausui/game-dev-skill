# Suite conventions

Contents: Skill anatomy · Description rules · Detection · Evidence labels · Rigor

## Skill anatomy (every skill in this suite)

```text
<id>/SKILL.md            frontmatter: name (= dir), description · body <500 lines
<id>/references/*.md     depth, loaded on demand; linked 1 level from SKILL.md
<id>/templates/*.md      copy-and-fill artifacts (placeholders, no assumed stack)
<id>/scripts/*.py         deterministic helpers: stdlib only, --help, exit 0/1/2,
                          read-only unless output path is explicit
```

Body sections, in order: outcome → **When to use / Not this skill** → workflow
(inspect before editing; end with a check the agent can run) → patterns →
**## Gotchas** (symptom → cause → remedy) → **## Version notes** (dated) →
supporting files → definition of done. Explain *why* a rule exists; cut what a
capable model already knows. Match freedom to fragility: exact steps for
fragile sequences (saves, publishing), heuristics for open craft (feel, level
pacing).

## Description rules (routing depends on this field alone)

- 300–700 chars, third person, ≤1024 hard cap; no angle brackets/XML.
- Open with the job, then concrete trigger language: user phrases, symptoms,
  file/API names.
- End with `Not for <neighbour job> (<neighbour skill>).` — one neighbour named
  per clause; this prevents two skills claiming one request.
- Every skill: ≥3 should-trigger + 1 near-miss prompt in the suite
  `evals/triggers.json` (see `SKILL-AUTHORING.md`).

## Detection table (profile before coding)

Recorded profile (`docs/ARCHITECTURE.md ## Project profile`) beats guessing.
Otherwise: target folder's manifests first, then docs, then imports.
`Cargo.toml`+bevy→Rust/Bevy · `project.godot`→Godot · `Assets/`+`ProjectSettings/`→Unity ·
`*.uproject`→Unreal · `package.json`+phaser/pixi/three→web · `go.mod` ebitengine→Go ·
`conf.lua`→LÖVE · pygame import→Python · `game.project`→Defold · `.rbxl`/Rojo→Roblox.
Pinned version comes from lockfile/manifest/`ProjectVersion.txt` — examples from
newer versions must be adapted and flagged, never applied blindly.

## Evidence labels (used by qa, gameplay, planning)

| Label | Means | May claim |
| --- | --- | --- |
| `natural-play` | Real inputs, no cheats/teleports/debug hooks | "Player can …" |
| `seeded-run` | Deterministic seed/bot/autoplay through real input path | Outcomes under that seed; note seed |
| `debug-run` | Teleports, unlocked state, debug hooks, edited saves | Mechanic works; **not** that a player reaches it naturally |
| `headless` | Tests/logic without rendering | Rules/logic only |
| `screenshot` | Static capture | Layout existed at that moment only |
| `not-assessed` | Could not check (permission/toolchain/access) | Nothing — record blocker + manual steps |

A teleported/debug session is never reported as a natural clear. Logic-green
≠ a stranger can finish.

## Rigor (one knob, per-system overrides)

`minimal` terse docs + gate/smoke · `standard` + system specs, scenario QA,
one independent review · `full` + traceability, bot playtests, visual-critic
gate. Overrides: a high-risk system (combat, economy, saves) can be held to a
higher tier inside a minimal project. Personal overrides (review solo vs team)
belong in gitignored local config, not shared docs.
