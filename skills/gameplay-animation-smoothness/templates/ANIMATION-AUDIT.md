# Animation Smoothness Audit — <YYYY-MM-DD>

## 1. Context

| Field | Value |
| --- | --- |
| Project | {{game}} |
| Commit / working tree | `<hash or "no commits">`, `<clean/dirty>` |
| Build | `<debug / release>`, {{run command / release command}} |
| Engine / stack | {{engine + pinned version}} |
| Hardware / OS | `<CPU/GPU, macOS version>` |
| Display | `<resolution @ Hz>` |
| Input | `<keyboard / mouse / both>` |
| Auditor | `<agent or person>` |
| Date | `<YYYY-MM-DD>` |
| Scope | `<areas, screens, scenarios>` |
| Mode | `<audit only / audit + fixes>` |
| Evidence location | `<folder or links>` |

## 2. Executive summary

- **Overall score:** `<x.xx / 5.00>`
- **Band:** `<Benchmark quality / Polished / Playable, needs polish / Rough / Not acceptable>`
- **Gate status:** `<Pass / Conditional / Not ready>`
- **Confidence:** `<High / Medium / Low>`
- **Summary:** `<2–4 sentences on the animation experience and the biggest lever.>`

**Top strengths to preserve**

1. `<...>`
2. `<...>`
3. `<...>`

**Top issues to fix**

1. `<...>`
2. `<...>`
3. `<...>`

## 3. Hard gates

| Gate | Status | Evidence | Notes |
| --- | --- | --- | --- |
| G1 Logic independence | `<pass/conditional/fail>` | `<...>` | `<...>` |
| G2 Board coherence | | | |
| G3 No softlock | | | |
| G4 Input responsiveness | | | |
| G5 Frame pacing | | | |
| G6 Motion safety | | | |
| G7 Cancellation | | | |
| G8 State transitions | | | |
| G9 Reduced motion | | | |
| G10 Color independence | | | |

Any release-blocking failure: `<yes/no>` → overall status `<...>`.

## 4. Scorecard

| Area | Weight | Score (1–5) | Weighted | Confidence | Key evidence |
| --- | ---: | ---: | ---: | --- | --- |
| A. Falling blocks | 15% | | | | |
| B. Movement and rotation | 15% | | | | |
| C. Line clearing | 25% | | | | |
| D. Landing and locking | 15% | | | | |
| E. Game feedback | 10% | | | | |
| F. UI and menu | 10% | | | | |
| G. Frame pacing | 10% | | | | |
| **Total** | **100%** | | **`<x.xx>`** | | |

Calculation: `A×0.15 + B×0.15 + C×0.25 + D×0.15 + E×0.10 + F×0.10 + G×0.10`

## 5. Findings

### 5.1 Summary

| ID | Area | Severity | Title | Status |
| --- | --- | --- | --- | --- |
| ANIM-001 | `<A–H>` | `<Blocker/High/Medium/Low/Delight>` | `<...>` | `<Open/Fixed/Verified>` |
| ANIM-002 | | | | |

Severity: **Blocker** = play/state/gate failure · **High** = core-loop jank · **Medium** = secondary polish · **Low** = minor timing · **Delight** = optional enhancement.

### 5.2 Details

#### ANIM-001 — `<title>`

- **Area:** `<A–H>`
- **Severity:** `<...>`
- **Status:** `<Open/Fixed/Verified>`
- **Evidence:** `<timestamp/frame number/capture/file:line>`
- **Repro:** `<numbered steps>`
- **Expected:** `<what should happen, with target timing>`
- **Actual:** `<what happens>`
- **Player impact:** `<...>`
- **Kid impact:** `<confusing / too fast / too flashy / fine>`
- **Suggested fix:** `<smallest safe change; which file; view vs logic>`
- **Effort:** `<S <1h / M 1–4h / L 1–2 days / XL architecture>`
- **Verification:** `<scenario + evidence to capture>`

#### ANIM-002 — `<title>`

- **Area:** `<...>`
- **Severity:** `<...>`
- **Status:** `<...>`
- **Evidence:** `<...>`
- **Repro:** `<...>`
- **Expected:** `<...>`
- **Actual:** `<...>`
- **Player impact:** `<...>`
- **Kid impact:** `<...>`
- **Suggested fix:** `<...>`
- **Effort:** `<...>`
- **Verification:** `<...>`

## 6. Animation inventory

| ID | Area | Trigger | What moves/changes | Duration | Easing | Blocks gameplay? | Owner file | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-01 | A | Gravity step | Active piece position | `<...>` | `<...>` | `<no/yes>` | `src/systems/view.rs` | `<...>` |
| INV-02 | A | Soft drop | | | | | | |
| INV-03 | A | Hard drop | | | | | | |
| INV-04 | B | Move left/right | | | | | | |
| INV-05 | B | Rotate CW/CCW | | | | | | |
| INV-06 | B | Hold | | | | | | |
| INV-07 | C | {{reward tiers in this game, small→large}} | | | | | | |
| INV-08 | D | Lock | | | | | | |
| INV-09 | E | Score gain | | | | | | |
| INV-10 | E | Combo | | | | | | |
| INV-11 | E | Level-up | | | | | | |
| INV-12 | E | Game over | | | | | | |
| INV-13 | E | Pause/resume | | | | | | |
| INV-14 | F | Menu/play/pause/restart | | | | | | |
| INV-15 | F | Button hover/press/release | | | | | | |
| INV-16 | F | Mascot idle | | | | | | |
| INV-17 | F | Window resize | | | | | | |

## 7. Area notes

### A. Falling blocks

- Observations: `<...>`
- Pass/fail vs targets: `<...>`
- Gaps: `<...>`

### B. Movement and rotation

- Observations: `<...>`
- Pass/fail vs targets: `<...>`
- Gaps: `<...>`

### C. Line clearing

- Observations: `<...>`
- Frame-by-frame timeline: `<...>`
- Multi-line comparison: `<...>`
- Board state after clear: `<...>`
- Gaps: `<...>`

### D. Landing and locking

- Observations: `<...>`
- Lock-delay interaction: `<...>`
- Gaps: `<...>`

### E. Game feedback

- Observations: `<...>`
- Gaps: `<...>`

### F. UI and menu

- Observations: `<...>`
- Gaps: `<...>`

### G. Frame pacing

- Observations: `<...>`
- Gaps: `<...>`

## 8. Performance measurements

| Scenario | Build | Duration | fps avg | p50 ms | p95 ms | p99 ms | Spikes > 33 ms | Notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Idle fall | `<release>` | 60 s | | | | | | |
| Repeated clears | | 60 s | | | | | | |
| Menu idle | | 60 s | | | | | | |
| Resize stress | | 15 s | | | | | | |

Instrumentation: `<temporary Time<Real> probe / diagnostics / other>`. Removed before commit: `<yes/no/N/A>`.

## 9. Kids-first and accessibility review

| Check | Result | Notes |
| --- | --- | --- |
| Clarity before spectacle | `<pass/partial/fail>` | |
| Short and predictable | | |
| Gentle intensity (no shake/zoom/strobe) | | |
| Proportional celebration | | |
| Forgiving failure | | |
| No overstimulation | | |
| Color + shape, not color alone | | |
| Readable text/contrast at target size | | |
| Reduced-motion path | | |
| Flashing ≤ 3 Hz | | |

## 10. What already works

- `<...>`
- `<...>`
- `<...>`

Protect these during fixes: `<...>`

## 11. Prioritized backlog

### Now (highest impact, smallest safe change)

| Order | Finding | Fix | Effort | Expected score gain |
| ---: | --- | --- | --- | --- |
| 1 | `<ANIM-...>` | `<...>` | `<S/M/L>` | `<area: +x>` |

### Next

| Order | Finding | Fix | Effort | Expected score gain |
| ---: | --- | --- | --- | --- |
| 1 | | | | |

### Later / Delight

| Order | Finding | Fix | Effort | Expected score gain |
| ---: | --- | --- | --- | --- |
| 1 | | | | |

## 12. Verification plan

- [ ] Re-run scenarios: `<S1, S3, S10, ...>`
- [ ] Capture before/after at `<60/120 fps>`
- [ ] Frame probe: p95 ≤ 16.7 ms; no spikes > 33 ms
- [ ] Pause/resume during clear and feedback
- [ ] Resize and focus-loss checks
- [ ] Reduced-motion check
- [ ] {{project test-gate commands from profile}}

## 13. Re-audit

| Area | Previous | Current | Delta | Notes |
| --- | ---: | ---: | ---: | --- |
| A | | | | |
| B | | | | |
| C | | | | |
| D | | | | |
| E | | | | |
| F | | | | |
| G | | | | |
| Overall | | | | |

Findings closed: `<...>` · Regressions: `<...>` · Remaining blockers: `<...>`

## 14. Sign-off

- **Auditor:** `<...>`
- **Date:** `<...>`
- **Next review trigger:** `<after fix X / before release / next phase>`
- **Next session prompt:** `<...>`

## Appendix — evidence index

| File / link | Scenario | Timestamp | Notes |
| --- | --- | --- | --- |
| `<...>` | | | |
