# Migration & corruption test matrix

Golden files: one fixture per shipped format version, kept forever.

| Case | Setup | Expected |
| --- | --- | --- |
| Current version round-trip | save → load | identical data |
| Old version | golden fixture v(n-1) | migrated values correct; re-save upgrades |
| Missing file | no file / no dir | defaults; dir created on save |
| Truncated file | cut bytes mid-record | defaults or partial-with-log; never panic |
| Foreign/garbage | random bytes, wrong magic | defaults + logged; original kept as `.corrupt` for support |
| Future version | version > current | graceful refusal/defaults + clear log (no crash) |
| Read-only location | unwritable dir | in-memory play continues; error logged |
| Atomicity | kill during write (where testable) | previous good save intact |

Record-once/reset cases (stats): record → restart → record again (no double),
pause exclusion for timers, NEW BEST marker only on true increase.
