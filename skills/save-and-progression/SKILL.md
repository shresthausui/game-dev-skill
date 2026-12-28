---
name: save-and-progression
description: >
  Persists game data safely: settings, best scores, save slots and autosave,
  versioned formats with migration, corruption-tolerant loading, and
  progression systems (achievements, unlocks, currencies, meta-progression).
  Use when adding any save/load, settings, records, unlocks, or persistent
  progression. Not for the rules that compute the data being saved (use
  gameplay-engineering), the screens showing it (use game-ui), or balance
  intent for rewards (use game-design).
---

# Save & Progression — crash-safe, corrupt-tolerant, versioned

Saved data is a promise: loading must never crash, old saves must migrate
or fail gracefully, and a half-written file must never destroy a good one.
Progression design (`game-design`) decides rewards; this skill owns keeping
them intact.

## When to use

- Settings/best-scores persistence, save slots/autosave, cloud/steam saves.
- Achievements, unlock graphs, currencies/stores, meta-progression hooks.

**Not this skill:** computing scores/state (`gameplay-engineering`), reward
balance intent (`game-design`), settings screens (`game-ui` — this skill
supplies the store API).

## Workflow

### 1. Inventory the data

Per datum: identity (per-profile? per-difficulty? per-slot?), lifetime,
sensitivity (settings vs progress vs records), and reset semantics
(new game ≠ delete records unless designed so). Separate *settings*
(user prefs), *progress* (campaign state), *records* (bests/stats) —
they migrate and reset differently.

### 2. Format: versioned from day one

Header/magic + explicit `version` field. Prefer boring formats (JSON/TOML/
binary via engine) over hand-rolled — unless dependency constraints argue
otherwise, in which case keep the format trivially parseable and tolerant
(see example). Record schema changes in a migration table; old versions
load through migrations or are rejected with a player-safe message.

### 3. Crash-safe writes

Write temp file → fsync where the platform API allows → atomic rename over
the target. Never truncate-then-write the only copy. Autosave points stated
(safe moments only — not mid-transaction states unless designed); slot
metadata (timestamp, summary) written consistently with payload.

### 4. Tolerant loads

Missing file → defaults. Corrupt/truncated/foreign content → defaults +
logged warning, never panic/index error. Unknown fields ignored
(forward-compat); missing fields defaulted (backward-compat). Validate
ranges (negative scores, absurd levels) by clamping/rejecting per field.

### 5. Record-once semantics for stats/bests

Stats accumulate in rules state during play (paused time excluded, resets
with run state); recording happens exactly once at the designed moment
(game-over detection) behind a guard flag cleared on restart; "NEW BEST"
only when the stored value actually increased — display reads the store,
never recomputes from memory of the run.

### 6. Progression integrity

Unlocks/achievements/currency mutations go through one store API (no
scattered file writes); transactions are all-or-nothing where economy is
involved; seeded RNG state saved only if replay determinism is promised.
Anti-cheat scope stated honestly (local saves are player-editable — design
accordingly; server authority is a `gameplay-engineering`/network decision).

### 7. Paths & platform storage

Use the platform application-data location (profile records it), fall back
gracefully without `$HOME`/permissions (in-memory defaults + log). Never
write saves into the install folder or source tree. Test: missing dir,
read-only dir, corrupt file, disk-full simulation where feasible.

## Gotchas

- **Truncate-then-crash:** power loss mid-write destroys the save → fix:
  temp+rename atomicity (§3).
- **Version-less format:** next release can't read old saves → fix: version
  field from the first shipped format; migration tests with golden files.
- **Double-recorded best:** restart re-records same run → fix: recorded-once
  guard (§5), test run→restart→run.
- **Paused time in stats:** elapsed includes menus → fix: tick run clock only
  in playing state (rules), test pause exclusion.
- **Silent parse failure → zeroed progress with no log:** fix: tolerant parse
  + logged reason + backup of unreadable file (rename `.corrupt`) for support.
- **CWD-relative saves vanishing:** depends on launch directory → fix:
  platform app-data path resolution (§7).

## Version notes

- Format/serialization libs and platform storage APIs are engine/version
  specific — use the project's pinned choices; adding a serialization
  dependency needs approval (a tolerant line format may beat a new crate
  for trivial records). Worked example: `references/examples-blocky.md`.
  Reviewed 2026-12-28.

## Supporting files

- `references/examples-blocky.md` — tolerant best-score store (record-only-raises, corrupt→zeros).
- `references/MIGRATION-TESTS.md` — golden-file/migration/corruption test matrix.

## Definition of done

- [ ] Versioned format; missing/corrupt/foreign loads default safely + log.
- [ ] Atomic writes; autosave/slot semantics stated and tested.
- [ ] Record-once + reset semantics tested (incl. paused-time exclusion).
- [ ] Platform paths verified; golden migration tests for shipped versions.
