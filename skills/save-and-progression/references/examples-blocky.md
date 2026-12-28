# Worked example: tolerant best-score store (BLOCKY ADVENTURE)

Extracted 2026-12-28. Pattern for trivial record persistence without new deps.

- **Pure core:** `BestScores` record — per-difficulty bests, record only raises,
  hand-rolled `key=<u32>` line format (tolerant parse: bad lines ignored).
  No serialization dependency added; JSON explicitly deferred to a later
  full-save phase (decision recorded).
- **IO store:** loads at startup from the platform app-data path
  (macOS `~/Library/Application Support/<Game>/…`, `~/.<game>/` elsewhere,
  cwd fallback without `$HOME`); missing/corrupt/unreadable ⇒ zeros;
  save errors logged, never fatal. Round-trip + corrupt + missing-file tests.
- **Run stats in rules:** pieces placed on every lock, clears/combo maxima in
  the scoring function, elapsed ticked only while playing (paused excluded);
  all reset with run state.
- **Record-once:** game-over detection records exactly once behind a guard
  flag cleared on restart; summary shows NEW BEST only when truly beaten.
  Verified end-to-end: first run wrote the file + marker; second lower run
  left best untouched.
