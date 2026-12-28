---
name: game-performance
description: >
  Profiles and fixes game performance measure-first: frame budgets, CPU vs
  GPU triage, draw-call/batch and allocation costs, GC/frame spikes, texture/
  memory budgets, and platform scaling options. Use when FPS drops, stutters,
  hitches on events, or a build feels heavy on target devices. Not for feel/
  smoothness judgement calls (use gameplay-animation-smoothness — it consumes
  these measurements), asset creation (use game-art-assets), or correctness
  bugs (use qa).
---

# Game Performance — measure first, fix the biggest cost, re-measure

Optimisation without a profile is guessing with extra steps. Every perf
claim carries numbers: device, build (release unless stated), scene/run,
metric, before/after. Emulated/editor numbers are labelled as such and never
reported as device results.

## When to use

- Low FPS, frame spikes (clears, spawns, loads), battery/thermal issues.
- Pre-release budget checks on min-spec/target devices.

**Not this skill:** judging feel (animation skill — which needs your frame
data), creating smaller assets (art skill — you set the budget, it cuts),
correctness QA.

## Workflow

### 1. Define the budget & scene

Platforms + min-spec device, target (e.g. 60fps, p95 ≤16.7ms, no spike
>33ms in core path), worst-case scene/run (not the menu). Record in profile.

### 2. Measure before touching

Release build, representative run ≥60s (or scripted worst case, labelled).
Capture: frame-time p95 + spike list with timestamps/scenes, CPU vs GPU
bound?, draw calls/triangles, allocations/GC, memory/textures, load times.
Engine profilers first; temporary probes second (remove before shipping).

### 3. Triage by biggest cost

CPU-bound → systems/logic/AI/physics costs, per-frame allocations, layout/
text relayout, unbatched spawning churn. GPU-bound → overdraw, shader cost,
texture size/format, post effects, unbatched draws. Memory → texture/audio
budgets, asset residency/streaming. Fix order = measured cost order.

### 4. Fix with patterns, not micro-guesses

- Reuse/pool hot entities & particles (hard caps); batch draws; cache
  layouts/text; stagger expensive searches (pathfinding) across frames.
- Fixed-timestep sim decoupled from render; interpolation instead of
  physics-rate rendering.
- Asset levers recorded with `game-art-assets`: compression formats,
  mipmaps, audio streaming, LOD/instancing where the engine supports them.
- Platform scaling as designed fallbacks (resolution/dynamic res, quality
  tiers), never silent degradation in the core path.

### 5. Re-measure & lock in

Same run/device/build type, before/after table. Add the worst case to the
regression set (scripted scene/seed or perf smoke in `qa`) so it stays fixed.
Label every number (device/editor/headless). Gate: budget met or explicit
CONCERNS with the remaining cost named.

## Gotchas

- **Debug-build numbers:** profile dev builds lie (opt levels) → measure
  release for ship claims; state profile always.
- **Average FPS masking spikes:** mean fine, hitches remain → report p95 +
  worst spikes with scene tags, not just averages.
- **Optimising the wrong bound:** adding pooling while GPU-bound → triage
  CPU/GPU first (§3), re-check after each fix.
- **Editor ≠ device:** editor/play-in-editor overheads vanish or invert on
  device → device/emulated labels mandatory.
- **Allocation death by a thousand cuts:** per-frame strings/layouts →
  grep hot paths for alloc patterns; measure GC pauses specifically.
- **One-device victory:** fixed on the dev machine only → re-measure on
  min-spec/target before claiming PASS.

## Version notes

- Profiler APIs/flags are engine+version specific — use the project's pin
  (adapter). Targets above are defaults; record profile-specific budgets in
  the project profile. Reviewed 2026-12-28.

## Supporting files

- `references/PROFILING-RECIPES.md` — per-stack measurement commands + report format.

## Definition of done

- [ ] Budget + worst-case scene defined; baseline measured (labelled).
- [ ] Biggest cost fixed; before/after with same method/device.
- [ ] Worst case added to regression set; remaining costs named honestly.
