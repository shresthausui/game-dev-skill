# Review modes (inside qa — not separate skills)

Pick the mode the user asked for; report findings in qa severity format.
Reviews are read-only unless fixes are requested.

| Mode | Asks | Evidence |
| --- | --- | --- |
| Design review | Do specs/mechanics match pillars, MDA intent, audience? Cascade of a change traced? | spec ↔ code ↔ play evidence |
| Code review | Correctness, boundaries, hot-path costs, test quality? | file:line, gate output |
| Balance check | Curves plotted to end? Seeded A/B deltas? Soft-lock/stall paths? | data tables, bot runs (labelled) |
| Asset audit | Bible compliance, import settings, budgets, provenance rows? | contact sheet, manifest |
| Scope check | Roadmap vs brief drift? Cut list honoured? Placeholder creep? | brief/roadmap diff |
| Tech-debt | Boundary violations, duplicated rules, untestable hotspots — ranked by risk | prioritised backlog, no drive-by fixes |
| Consistency | Docs/design/code/tests agree on same behaviour? | disagreement list (doc bug vs code bug — say which) |

Gate verdicts (phase/milestone): PASS / CONCERNS / FAIL / NOT ASSESSED per
`game-planning` GATES-AND-CUTS. Independent reviewer ≠ author at standard/full.
