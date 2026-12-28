# Camera systems

Contents: 2D follow · 3D framing · Anti-clip · Handoffs · Tests

## 2D follow

Deadzone (box/ellipse the target can move in before the camera follows) +
look-ahead toward velocity/facing, smoothed with frame-rate-independent
damping. Snap only on teleports/respawns (explicit snap API). Zoom follows
speed only if the design says so — keep the readable area guaranteed.

## 3D

Orbit (third-person): yaw/pitch collision sphere-cast against world, soft
return, no forced rotation stealing input. First-person: yaw/pitch on the
avatar, FOV stated, head-bob optional + toggle. Split-screen: per-viewport
deadzone/follow, shared rules clock.

## Anti-clip & invariants

Camera never tunnels through walls into void; near-plane/occluder handling
stated (fade, pull-in, or cut — pick one, test corners/doorways). Player
body stays on screen by construction: test worst-case (max speed toward
screen edge, teleport, resize, aspect change).

## Handoffs

Cutscene/UI cameras own framing temporarily, then return control on a marked
point with look direction restored (`input-and-controls` cutscene handoff).
Shake/juice writes only an offset layer on top of follow output
(`gameplay-animation-smoothness` owns shake magnitude).

## Tests

Headless: follow output for scripted target paths (deadzone stillness,
look-ahead bounds, snap correctness). Runtime screenshots at extremes
(corners, teleports, resize) — visual claims need `screenshot` evidence.
