# Device checklist (feed rows into qa scenarios)

Contents: Keyboard/mouse · Touch · Gamepad · Cross-device

## Keyboard/mouse

- [ ] Held direction repeats after delay at stated rate; wall contact stops cleanly.
- [ ] Opposite direction press/release switching verified both orders.
- [ ] Tap actions fire once (no hold re-fire); key repeat OS-level cannot double-fire.
- [ ] Focus loss mid-hold: no stuck action on refocus; pause clears held state.
- [ ] Mouse: click vs drag distinguished; pointer capture outside window handled.

## Touch

- [ ] Multi-touch: per-pointer tracking (finger 2 acts while finger 1 holds/drags).
- [ ] Gesture thresholds tested at boundaries (tap vs flick by time+distance+velocity).
- [ ] UI-zone presses don't leak into board gestures; buttons ≥44pt/48dp (kids: larger).
- [ ] Palm/rejection artefacts: stray touches don't fire one-shot actions twice.

## Gamepad

- [ ] Deadzones (radial) + response curves; no drift at rest.
- [ ] Rebinding conflicts detected; defaults restorable.
- [ ] Menu navigation (d-pad/stick + confirm/back) complete without mouse.

## Cross-device

- [ ] Device switching rule (if any) tested both directions; no stuck halves.
- [ ] Pause during every held/gesture state resumes cleanly (no phantom fire).
- [ ] Rebind persisted + reloaded; missing/corrupt bindings fall back to defaults.
