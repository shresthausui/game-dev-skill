---
name: doc-optimization
description: >
  Audits, compresses, and restructures project Markdown documentation to cut
  agent/human context cost without losing meaning — deduplication,
  cross-referencing, progressive-disclosure restructuring, and verification
  that requirements, decisions, and edge cases survived. Use when docs grow
  verbose, duplicated, contradictory, or expensive to load each session. Not
  for writing new design content (use game-design/game-planning), code
  comments, or deleting project knowledge to hit a word target.
---

# Doc Optimization — smaller expression, identical knowledge

Core principle: **optimise the expression, not the knowledge.** A smaller
document that makes an agent misunderstand the project is a failed
optimisation. Correctness outranks compression, always.

## When to use

- Docs duplicated across files, bloated histories loaded every session,
  contradictions between status/design/architecture docs.
- Restructuring into core/peripheral layers so sessions load less.

**Not this skill:** creating the knowledge (`game-design`, `game-planning`),
source-code changes (never — Markdown only), deleting originals.

## Safety rules (mandatory)

- Never change intended meaning, invent requirements, or silently resolve
  conflicts (flag them). Never drop mechanics, constraints, edge cases,
  warnings, or decision rationale. Never alter technical identifiers, paths,
  or API names. Never delete files; moves require link updates + rationale.
- If a passage can't be shortened safely, keep it. Concise ≠ cryptic.

## Workflow

### 1. Audit before editing

Inventory Markdown files: purpose, size, duplication, cross-links,
contradictions/staleness, per-session load cost (what `AGENTS.md` forces
every session to read). Produce the plan (files, redundancies,
consolidations, must-not-change list) before touching anything.

### 2. Backup = git

Ensure a clean committed state or branch first; all changes reviewable and
reversible via diff. No backup branch gymnastics beyond normal git hygiene.

### 3. Refactor

- One authoritative home per fact; other files link instead of repeating.
- Bullets/tables over prose where meaning allows; cut filler/intros/repeats.
- Progressive layers when helpful: L1 session-core (status, roadmap current
  phase, arch boundaries), L2 domain docs (design/systems), L3 deep
  references (audits, histories, skill docs). Don't force layers onto a
  structure that already works; don't move files without updating links.
- Keep identifiers/paths byte-identical; keep warnings/edge cases verbatim-ish.

### 4. Verify meaning preservation

Diff-review every hunk against the original: requirements intact? edge
cases/exceptions present? decisions/rationale preserved? links resolve?
contradictions untouched-but-flagged? Spot-check by asking a fresh session
(or yourself cold) the project's key questions from the new docs.

### 5. Report

Files reviewed/optimised, size before/after (lines/approx tokens), % change,
consolidations, unresolved conflicts flagged for human decision, anything
judged not safely compressible.

## Gotchas

- **Compression by deletion:** facts lost to hit a target → fix: revert that
  hunk; target is a direction, not a quota.
- **Silent conflict resolution:** picking one of two contradictory specs →
  fix: keep both, flag with date/source, ask owner.
- **Link rot:** moved/renamed file breaks references → fix: link-check pass
  (search old paths) before finishing.
- **Cryptic compression:** keyword soup only the author understands → fix:
  clarity test — a fresh reader must reconstruct intent unaided.
- **Archiving by deleting:** history erased → fix: move to archive/progress
  files with links; git history is the ultimate backup, docs stay navigable.

## Version notes

- Token estimates are rough (lines×~10 tokens is enough for reporting);
  measure what matters: per-session loaded set. Reviewed 2026-12-28.

## Definition of done

- [ ] Audit/plan done before edits; git-reversible.
- [ ] Meaning preserved (diff-verified); conflicts flagged, not resolved silently.
- [ ] Links resolve; session-core load measurably smaller or honestly unchanged.
- [ ] Report with before/after + human-review flags.
