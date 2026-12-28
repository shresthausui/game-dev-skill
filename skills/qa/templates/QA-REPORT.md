# QA Report — <YYYY-MM-DD> — <Task/Scope>

## Summary

- **Verdict:** <PASS | CONCERNS | FAIL | NOT ASSESSED>  (evidence labels: natural-play/seeded-run/debug-run/headless/screenshot/not-assessed)
- **Scope:** <full QA pass | task acceptance | targeted regression>
- **Commit / tree:** `<short hash>` (<clean | dirty: list files>)
- **Environment:** <OS + toolchain from profile>, profile <debug/release>, hardware/display if relevant
- **Task / acceptance:** <roadmap ID or request; quote criteria>

## Automated gate

| Check | Result | Evidence / notes |
| --- | --- | --- |
| <gate command 1 from profile> | <PASS/FAIL> | <output summary> |
| <gate command 2> | <PASS/FAIL> | <warnings vs baseline> |
| <tests> | <PASS/FAIL> | <N passed, M failed, K ignored> |
| <build> | <PASS/FAIL/N/A> | <...> |
| Targeted tests | <PASS/FAIL/N/A> | <command/test name> |

## Acceptance criteria

| Criterion | Verdict | Evidence |
| --- | --- | --- |
| <quote criterion> | <PASS/CONCERNS/FAIL/NOT ASSESSED> | <observation, path, command output> |

## Scenario results

| ID | Scenario | Verdict | Evidence / notes |
| --- | --- | --- | --- |
| QA-01 | Cold start and main menu | <verdict> | <evidence> |

## Findings

| ID | Severity | Summary | Repro | Expected vs actual | Evidence | Suggested next step |
| --- | --- | --- | --- | --- | --- | --- |
| QA-F1 | <Critical/High/Medium/Low> | <one line> | <steps/ref> | <expected vs actual> | <path or file:line> | <smallest next step> |

### Finding details

#### QA-F1 — <title>

- **Severity:** <Critical/High/Medium/Low>
- **Area / files:** `<src/...>`
- **Repro:**
  1. Launch app (`cargo run`) and focus the BLOCKY ADVENTURE window.
  2. <action>
  3. <observe>
- **Expected:** <...>
- **Actual:** <...>
- **Evidence:** `<path>` (app-window-only capture) / `<file:line>` / command output
- **Suggested fix (only if fixes requested):** <smallest safe change and layer>
- **Status:** <Open/Fixed/Re-verified/Won't fix>

## What works (preserve)

- <verified behavior worth protecting>

## Blockers, limitations, and not verified

- <toolchain/runtime/capture/input blockers; checks not run and why; manual steps needed>

## Evidence index

| Artifact | Path | What it shows |
| --- | --- | --- |
| <screenshot/clip/log> | `target/qa-evidence/<YYYY-MM-DD>/<file>` | <one line> |

## Documentation updates

- `docs/CURRENT_STATUS.md`: <updated / unchanged + reason>
- `docs/DEVELOPMENT_ROADMAP.md`: <task status if applicable>
- `docs/progress/DECISIONS.md`: <decision if changed>

## Modified files

- <none for audit-only; otherwise list files>

## Next session prompt

> <concise next step, unresolved blockers, and re-test instructions>
