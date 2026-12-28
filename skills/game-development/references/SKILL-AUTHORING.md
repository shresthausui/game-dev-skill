# Authoring/changing a skill in this suite

Contents: Add a skill · Change a skill · Evals · Validate

## Add a skill

1. **One coherent job.** Name it kebab-case (= directory = frontmatter `name`).
   If two neighbours could claim its requests, split or merge before writing.
2. Write `SKILL.md` per `CONVENTIONS.md` anatomy. Workflow must inspect state
   before editing and end with a runnable check (script, headless run, test,
   grep) — say what a pass looks like.
3. Put engine specifics in `references/adapters/`, genre specifics in
   `references/genres/`, worked examples in `references/examples-*.md`.
   Core body stays stack-agnostic; version-traps go in `## Version notes`.
4. Add templates (neutral `{{placeholders}}`) and only deterministic scripts
   (stdlib, `--help`, exit 0 pass / 1 issues / 2 wrong target).
5. Wire discoverability: router table row in `game-development/SKILL.md`,
   catalog row in repo `README.md`, eval cases (below). A skill nobody can
   reach is dead weight.
6. Record provenance in repo `NOTICE.md` if adapted from upstream — source,
   license, date. Keep license notices in redistributed files.

## Change a skill

- Description change = routing change: re-score evals before/after.
- Grow `## Gotchas` from real failures (symptom → cause → remedy), keep it exact.
- Refresh `## Version notes` dates when facts are re-verified; delete stale traps.
- Preserve the skill ID unless renaming is deliberate and all router/docs/evals
  references are updated in the same commit.

## Evals (eval-driven authoring)

Baseline first: run 2–3 representative tasks *without* the skill, note failures.
Then write the minimal skill that fixes them; iterate against the cases.

Per skill in `evals/triggers.json`:

```json
{
  "skill": "input-and-controls",
  "should_trigger": [
    "holding right should keep sliding after the first step, like DAS",
    "add gamepad support and let players rebind keys",
    "tap to rotate, drag to move on touch"
  ],
  "near_miss": [
    { "prompt": "make the landing feel heavier with squash and particles",
      "expected": "gameplay-animation-smoothness" }
  ]
}
```

Score manually or by model batch-review: expected skill picked for every
should-trigger; near-miss routed to its expected owner. Target 100% on our
small set before shipping; record regressions in the commit/PR description.
For a new/rewritten skill, optionally run an outcome A/B: same task with and
without the skill, blind-judged, 3 runs each — keep the skill only if it wins.

## Validate

```sh
python3 tools/validate-skills.py --strict   # repo root
python3 skills/game-development/scripts/validate_skills.py --strict  # installed copy
```

Validator checks: frontmatter (name=dir, ≤64, lowercase-hyphen; description
≤1024, no XML brackets, has `Not for`), body <500 lines, `## Gotchas` present,
local links resolve, references ≤1 level deep + TOC over 100 lines, catalog
count matches README table. Warnings are errors under `--strict`.
