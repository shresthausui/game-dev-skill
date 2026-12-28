# Screen inventory format

One row per element per screen; keep in design docs, update same-task.

| Screen/state | Element | Action emitted | Visible in states | Input modes | Hidden ⇒ inert? (test) |
| --- | --- | --- | --- | --- | --- |
| Menu | Play | `start_game` | menu only | pointer/kb/pad focus | ☐ |
| Playing | HUD score | — (display) | playing only | — | ☐ |
| Paused | Resume | `resume` | paused only; HUD pause button hidden | all | ☐ |

Rules: every element emits a real action or is display-only; overlays hide
underlying controls *and* disable them; focus order = visual order; list
empty/error/loading states per screen (no blank-screen failures).
