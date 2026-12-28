---
name: game-ui
description: >
  Builds game UI — HUD, menus, overlays, buttons, screens — with theme tokens,
  responsive and safe-area layout, focus/gamepad navigation, and event-driven
  updates that never own game rules. Use when creating or fixing any screen,
  HUD element, button, layout/resize issue, or UI readability problem. Not for
  gameplay rules behind the UI (use gameplay-engineering), input device
  binding (use input-and-controls), or motion/transitions between states (use
  gameplay-animation-smoothness).
---

# Game UI — readable at a glance, honest under every input

UI presents state and emits actions; it never implements rules. Every visible
control must work, every transition must be perceivable, and layout must
survive the smallest supported window, the largest font setting, and the
strangest aspect ratio your platforms allow.

## When to use

- New/changed screens, HUD, overlays, buttons, tooltips, tutorials prompts.
- Resize/safe-area/localisation-breaks layout; contrast/readability fixes.

**Not this skill:** rules/scoring (`gameplay-engineering`), device capture
(`input-and-controls`), animation curves themselves
(`gameplay-animation-smoothness` owns timing; this skill owns surfaces).

## Workflow

### 1. Inventory surfaces before styling

Screens/states (menu, playing, paused, game-over…), each surface's elements,
actions emitted, input modes supported, and visibility per game state.
Hidden/covered elements must be inert (no hover/click leakage) — visibility
is part of the spec, tested in `qa`.

### 2. Theme tokens, one source

Colours, type scale, spacing, corner/shadow, and state colours (idle/hover/
pressed/disabled/selected) as named tokens in one theme module — screens
consume tokens, never raw literals scattered per screen. Text sizes are
budgets per audience (e.g. kids: primary actions ≥28px at reference size,
touch targets ≥44pt/48dp — record yours in the profile/style bible).
Colour is never the only channel: pair state with shape/icon/text.

### 3. Layout that degrades gracefully

Anchors/containers (engine-native), safe-area insets (notch/home-bar/TV
overscan), min/max sizes, and a tested small-window layout. Resize must
re-layout live without stale positions or overlaps; long localised strings
must fit or scroll — test with pseudo-long text. Prefer layout-stable motion
paths (transform/opacity) over per-frame layout-affecting properties.

### 4. Event-driven HUD

HUD reads state every frame cheaply or subscribes to change events — either
way it never mutates rules. Updates are diffed/bounded (no per-frame text
relayout churn for static labels). Buttons emit one action event; rapid
double-activation is guarded; every button has real hover/pressed/disabled
feedback. No fake/dead buttons — ever.

### 5. Focus & navigation

Keyboard/gamepad focus order matches visual order; focus ring visible;
confirm/back semantics consistent; modal overlays trap focus and restore it
on close. Mouse/touch users get pointer feedback equivalents. Focus state
survives resize and overlay show/hide.

### 6. Motion handoff

Entrance/exit, hover/press animation owned with `gameplay-animation-smoothness`
(durations/easing/accessibility there). UI motion never blocks input longer
than its stated budget and respects reduced-motion settings.

## Gotchas

- **Invisible-but-clickable:** hidden overlay buttons still receive clicks →
  cause: visibility without interaction gating → fix: disable/gate by state,
  runtime-test clicking through overlays.
- **Dark-on-dark text:** label colour token copied from another surface →
  fix: contrast check per surface (screenshot evidence), brighten token or add backing card.
- **Resize collapse:** frame/panels sized from stale rects → fix: recompute
  layout from current window rect every resize + screenshot at min/max sizes.
- **Per-frame layout churn:** margins/positions mutated per frame causing
  reflow jank → fix: transform/opacity motion, measure before keeping.
- **Focus lost on overlay:** keyboard users stranded after modal closes →
  fix: restore focus explicitly, test confirm/back paths.
- **Text overflow in localisation:** fixed-size boxes clip → fix: flexible
  containers + pseudo-localisation test (see `release-and-publishing`).

## Version notes

- Engine UI systems differ sharply (Bevy UI `Node` vs Godot `Control`s vs
  Unity UI Toolkit vs DOM) — use the project's adapter; verify whether your
  engine version moves UI nodes via transform or layout before animating.
  Reviewed 2026-12-28.

## Supporting files

- `templates/THEME-TOKENS.md` — token sheet to fill per project (style-bible-lite).
- `references/SCREEN-INVENTORY.md` — surface/action/visibility spec format + worked rows.

## Definition of done

- [ ] Every surface: elements, actions, visibility-per-state inventoried; no dead controls.
- [ ] Layout screenshot-verified at min/reference/max sizes + safe area; resize live-tested.
- [ ] Tokens single-sourced; contrast/readability checked with captures.
- [ ] Focus order + gamepad path work end-to-end; hidden UI inert.
