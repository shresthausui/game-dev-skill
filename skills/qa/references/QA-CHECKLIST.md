# QA Checklist (generalised)

Contents: Environment · Gate · Static audit · Scenario matrix · Findings

## 1. Environment & evidence

- Date, commit, `git status`, profile (stack, rigor, run/gate commands, window title).
- Evidence folder (project-ignored, e.g. `target/qa-evidence/<date>/` or
  `production/qa/evidence/`); artifacts verified non-empty before citing.
- Capture: target window/app only (recipes in `gameplay-animation-smoothness`
  CAPTURE.md). Missing permission ⇒ BLOCKED + visual claims NOT ASSESSED.

## 2. Automated gate (from profile — examples)

| Stack | Gate rows |
| --- | --- |
| Rust/Cargo | `cargo fmt --check` · `cargo check` · `cargo test` · `cargo build` |
| Node/web | typecheck/lint · unit tests · production build |
| Godot | headless import/check · test runner (non-zero exit on fail) |
| Unity | batchmode compile · EditMode/PlayMode tests (or BLOCKED) |

Record counts + new-vs-baseline warnings. Targeted tests for changed rules.

## 3. Static audit

- [ ] Boundaries: rules pure (no render/UI/engine-scene imports); UI emits actions, owns no rules; audio reacts, owns no state.
- [ ] State gating: gameplay input/effects only in play state; pause clears held input; timers freeze on pause.
- [ ] Restart completeness: *all* pending state (queues, timers, latches, effects) reset; no stale entities after restart-during-effect.
- [ ] Buttons: every control → real action; hidden/covered UI inert; no fake/TODO controls reachable.
- [ ] Hygiene: no reachable `todo`/unimplemented; no per-frame spawn/layout churn; no panics on user paths; saves/env handled.
- [ ] Tests: rule changes have tests; coverage gaps listed honestly, probed manually when touched.

## 4. Scenario matrix (adapt rows to genre; core smoke always)

| ID | Scenario | Pass criteria |
| --- | --- | --- |
| S01 | Cold start → menu/presentation | Window/app opens clean; title/menu correct; overlays hidden; quit exits clean |
| S02 | Start → core loop playable | Core verb responds immediately; fail/restart reachable |
| S03 | Each primary verb incl. edges/walls/limits | Exact stated behaviour at boundaries; illegal inputs rejected safely |
| S04 | Repeat/held & buffered inputs | Stated delay/rate/windows; no stuck input after pause/focus loss |
| S05 | Scoring/rewards/progression events | Values match spec data; multi-event ordering correct; reset clears |
| S06 | Pause/resume | Timers freeze; input ignored; resume with no jump/stuck state |
| S07 | Fail/game-over → restart/menu | Summary accurate; restart clean; records recorded-once |
| S08 | Resize + focus loss/regain | Layout live-resizes; no panic/stale layout/stuck keys |
| S09 | Save/load edges | Missing/corrupt/old saves load safely (see save skill) |
| S10 | Long session (60s+) | No leak/growth symptoms; logs clean |
| S11 | Bot/seeded run (standard/full) | Outcomes in band; seeds+policy+label reported |
| S12 | Feel/perf spot-check (if in scope) | Delegate deep pass to animation/performance skills; record measurements |

Record PASS/CONCERNS/FAIL/NOT ASSESSED + evidence label per row.

## 5. Finding format

Severity (Critical/High/Medium/Low) · repro from clean launch · expected vs
actual (one line each, tied to criteria/spec) · evidence (label + path or
`file:line` + command output) · scope (new vs pre-existing — check diff/log) ·
smallest next step. Never merge distinct bugs into one finding.
