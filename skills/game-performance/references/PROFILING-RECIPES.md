# Profiling recipes & perf report format

Contents: Measure · Report · Regression lock-in

## Measure (pick per profile stack; record exact commands)

- Engine profiler snapshot over the worst-case scene (release build).
- Frame-time log: temporary probe printing p95/max + spike timestamps with
  scene tags (remove probe before shipping; note it measured `Time<Real>`-
  style real time, not pausable game time).
- Draw calls / triangles / texture memory from engine stats or build report.
- Allocation/GC: engine allocator stats or allocation sampling on hot paths.
- Battery/thermal (mobile): time-to-throttle on target device, labelled.

## Report format

| Field | Value |
| --- | --- |
| Device / OS / build config | |
| Scene/run (seed if scripted) + duration | |
| CPU-bound or GPU-bound (evidence) | |
| Frame p95 / worst spikes (when) | |
| Draw calls / tris / memory | |
| Biggest cost + fix applied | |
| Before → after (same method) | |
| Evidence label (device/editor/headless) | |

## Regression lock-in

Add the worst-case scene/run to `qa` as a perf smoke (budget assertion or
recorded baseline + tolerance). Re-run on min-spec before every release
candidate (`release-and-publishing` gate).
