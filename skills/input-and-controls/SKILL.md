---
name: input-and-controls
description: >
  Designs and implements player input as named actions across
  keyboard/mouse/touch/gamepad: polling vs events, held-repeat (DAS/ARR-style),
  buffering and coyote windows, gestures, state gating, rebinding with
  conflict detection, and accessibility alternatives. Use when adding or
  fixing controls, movement feel from the input side, touch/gesture play, or
  remapping. Not for deciding what actions exist or why (use game-design),
  the visual feel of the response (use gameplay-animation-smoothness), or
  implementing the rules those actions trigger (use gameplay-engineering).
---

# Input & Controls — named actions, honest feel

Players forgive difficulty; they don't forgive input that lies. Input maps
to **named actions** (verbs from `game-design`), never raw device codes
scattered through gameplay code. One pipeline serves every device: devices
differ in binding, never in action semantics.

## When to use

- New/fixed controls, held-direction repeat, touch gestures/buttons,
  gamepad, rebinding, accessibility alternatives (hold-vs-toggle, remap).
- "Movement feels unresponsive/sticky" when the cause may be input-side.

**Not this skill:** action invention/mechanical intent (`game-design`),
tween/juice of the response (`gameplay-animation-smoothness`), rules the
action triggers (`gameplay-engineering`), menu focus/HUD (`game-ui`).

## Workflow

### 1. Action inventory

List verbs with required properties: tap vs hold, edge vs level, repeat
behaviour, simultaneity (chords), precision needs, context (menus vs play).
Every device binding derives from this list; no verb, no binding.

### 2. Capture layer (per device, one place)

Poll or event-capture raw input → normalize to actions with
pressed/held/released + timestamps (`now` from the game's clock namespace:
pausable virtual time for gameplay buffering). Deadzones for sticks,
pointer capture/IDs for multi-touch, focus-loss clearing (no stuck holds).

### 3. Held-repeat and buffering (choose per action, state in spec)

- **Repeat (DAS/ARR pattern):** initial delay then auto-repeat for held
  directions; last-direction-wins, opposite-release switches immediately.
  Tune delay/rate as data; test at walls (no phantom moves past contact).
- **Buffering:** a press slightly before the action becomes available
  (landing, cooldown end) still fires (window ~100–150 ms, tune per game).
- **Coyote/early windows** belong to the controller spec (`game-design`/
  `gameplay-engineering` numbers), consumed here as parameters.
- Edge-once semantics: frame-rate independent; holding never re-fires
  tap actions; a press during pause/freeze is buffered or dropped *by
  stated rule*, never stuck on resume.

### 4. Gestures (touch/mouse unified where possible)

One gesture interpreter for touch + mouse (same code path, per-pointer-id
tracking): drag = relative movement scaled to world units, tap = short/
small movement, flick = velocity-gated directional action (fires once),
drag-and-hold = soft/secondary action. Ignore gesture starts on UI/HUD
zones. Buttons, if kept, are fallbacks feeding the *same* action pipeline —
never a parallel system. Minimum target sizes for finger play (≥44pt/48dp,
kids larger) belong to `game-ui` layout; states here.

### 5. State gating and lifecycle

Actions accepted only in their states (play vs menus vs paused); pause
clears held/latched state; focus loss clears held; hidden UI can't consume
play actions; switching device class (keyboard press hides touch UI and
vice-versa) is an explicit, tested rule if the design wants clean modes.

### 6. Rebinding & accessibility

Rebind captures a chord, detects conflicts (same binding twice → offer
swap/cancel), persists via `save-and-progression` settings. Offer
alternatives for hard inputs: hold↔toggle, repeat-rate sliders, reduced
precision demands. Remapped input never changes action semantics.

## Gotchas

- **Just-pressed only:** symptom held direction moves once → cause: edge-only
  handling → fix: level+repeat state machine (§3), tested holding to a wall.
- **Stuck keys after pause/focus loss:** symptom piece keeps moving on resume
  → cause: latched held state survived → fix: clear on pause/hide/focus-out.
- **Frame-rate dependent repeat:** symptom faster at higher FPS → cause:
  per-frame counters → fix: timestamp-based delay/rate on virtual clock.
- **Gesture/button double-trigger:** tap on a button also spins the board →
  fix: UI zones excluded from gestures; buttons consume the pointer.
- **Diagonal/stick drift:** no/small deadzone → fix: radial deadzone + curve,
  tested at rest.
- **Mouse path ≠ touch path:** two interpreters drift apart → one interpreter,
  pointer-id keyed (mouse = fixed id), like the worked example below.

## Version notes

- Device APIs (Input System, Godot InputMap/actions, web Pointer Events,
  Bevy `ButtonInput`/touch) differ per engine version — check the project's
  pinned APIs via its adapter; names here are verbs, binding is local.
  Worked example (DAS 200ms/ARR 50ms, lock-delay manoeuvring, unified
  mouse/touch gestures): `references/examples-blocky.md`. Reviewed 2026-12-28.

## Supporting files

- `references/examples-blocky.md` — DAS latch, gesture interpreter, pointer-mode switching lessons.
- `references/DEVICE-CHECKLIST.md` — per-device capture/gating test rows for `qa`.

## Definition of done

- [ ] Actions named once; all devices feed the same pipeline.
- [ ] Repeat/buffer windows are data, timestamp-based, pause-safe.
- [ ] State gating + focus/pause clearing tested; no stuck input.
- [ ] Accessibility alternatives + rebinding conflicts handled or explicitly deferred.
