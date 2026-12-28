# Worked example: DAS + unified gestures (BLOCKY ADVENTURE)

Extracted 2026-12-28; illustrative numbers, copy the mechanisms.

- **DAS/ARR latch:** hold direction → 200ms delay → 50ms repeat; last-direction
  wins, releasing the newest direction falls back to a still-held opposite
  immediately. Move/rotate/hold work during lock delay with resets capped
  (15) so wiggling can't stall forever; a move that makes the piece airborne
  re-enters falling. Hard drop locks instantly. All covered by unit tests.
- **Re-read active entity per event:** movement processing re-reads the active
  piece for each queued event (stale-piece reuse bug found in review).
- **Unified pointer gestures:** mouse and touch share one per-pointer-id
  interpreter — drag = one cell per board cell dragged (reversible anchor),
  tap ≤300ms/≤0.5 cell = spin, drag-down-hold = soft drop, velocity-gated
  flick down = hard drop once, flick up = hold once; second finger tap spins
  while first drags. Presses starting on thumb-button/HUD zones are ignored
  by gestures. Buttons (72px thumb clusters) are fallback only, feeding the
  same action pipeline/DAS latch.
- **Pointer mode:** any pointer press shows touch UI; any gameplay key hides
  it (clean keyboard play); pause zeroes held holds; outside `Playing` the
  cluster/buttons are inert.
- **Verification:** synthetic-HID drive-bys (real OS events into the window)
  per scenario + unit tests for latch/gesture state machines. Physical
  touchscreen remained an explicit human playcheck — labelled, not claimed.
