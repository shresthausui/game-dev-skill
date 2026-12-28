# Adapter: Web (Phaser / PixiJS / three.js / plain Canvas) (stub)

Read when profile detects `package.json` with a web engine/framework or a
plain HTML/Canvas game.

## Detect

- Framework + pinned version from `package.json`/lockfile (Phaser/Pixi/three
  major versions change scene/render APIs frequently).
- Build tool + scripts (dev/build/test/lint) from `package.json` — recorded
  profile commands win.
- Entry points: `index.html`, bundler config, asset base paths for export.

## Gate / checks

```sh
# adapt names to profile
npm/pnpm run build && npm/pnpm test   # or bun/deno equivalents
```

Browser playtest: drive the built game with real keyboard/mouse/touch events
(headless browser where possible), assert state, capture screenshots at
desktop + mobile sizes. Label evidence (`seeded-run`, `screenshot`).

## Boundaries to map

Pure simulation module (no DOM/canvas imports) vs render/input adapters;
fixed-timestep sim with interpolated render where motion is continuous;
asset loading with failure fallback (no broken-image UI).

## Version notes

- Stub: expand per-framework with pinned-version patterns before tasks.
  Last reviewed 2026-12-28.
