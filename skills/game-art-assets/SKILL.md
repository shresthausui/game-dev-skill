---
name: game-art-assets
description: >
  Directs and pipelines game art assets: style bible, placeholder-first
  development, procedural-vs-authored asset decisions, sprite/texture/audio
  import settings, compression and memory budgets, and licence/provenance
  records for every third-party asset. Use when choosing an art style,
  generating/importing sprites/textures/audio files, fixing blurry/mis-scaled
  assets, or auditing asset quality. Not for motion/animation timing (use
  gameplay-animation-smoothness), screen layout (use game-ui), or how sounds
  mix (use game-audio).
---

# Game Art & Assets — style locked, placeholders honest, provenance clean

Art serves readability first. Lock the look in a one-page style bible, block
the game with honest placeholders, and keep a licence record for anything
not made by the team — generated, bought, or downloaded alike.

## When to use

- New art direction/style, sprite/texture/3D/audio-file intake, import bugs
  (blur, bleeding, wrong scale/pivot), asset audits, release asset checks.

**Not this skill:** animation curves/timing, UI layout, audio mixing —
this skill owns *static assets and their pipeline*.

## Workflow

### 1. Style bible before assets (template)

`templates/STYLE-BIBLE.md`: palette, line/shape language, pixel/scale unit
(anchor e.g. `1 unit = 1 tile/grid cell`), silhouette/readability rules at
smallest size, lighting/shading model, type pairing (with `game-ui` tokens),
references *described in words* (never traced/copied). Master anchors: 2–3
hero assets that define quality; everything else is measured against them.

### 2. Placeholder-first, labelled honestly

Greybox/procedural stand-ins are correct early — but label them (names,
debug colour, or manifest flag) so "placeholder shipped as final" is
greppable. Procedural generation at startup (textures/shapes) is a valid
shipping strategy when it hits the bible (crisp at all resolutions, no
missing-file mode). Default-colour voids and engine-default primitives in
player view are bugs at standard/full rigor.

### 3. Source → import pipeline

Per asset type record: source format/size, import settings (filtering,
compression, mipmaps, pivot/anchor, colour space sRGB vs linear data),
target size on device. Classic failures: blurry upscale (filtering/size),
atlas bleeding (padding), wrong pivot (animation jitter), non-uniform scale
(stretch), linear-vs-sRGB washed/dark sprites. Verify in-engine at min/max
window sizes with screenshots — file inspection alone proves nothing.

### 4. Budgets

Texture memory, draw-call/batch impact, audio file size, load time — set
budgets per platform in the profile, measure (engine profiler / build
report), compress deliberately (platform formats, ASTC/ETC/BC where the
engine supports; audio: mono SFX, vorbis/ogg music as supported).
`game-performance` owns measurement; this skill owns the knobs.

### 5. Provenance & licences (non-negotiable)

`templates/ASSET-MANIFEST.md`: every non-original asset row — file, source,
licence (CC0/CC-BY/MIT/paid…), attribution text required, date taken.
Generated assets: tool + prompt/process note. No asset ships without a row.
Attribution-required assets need their strings in credits/release docs
(`release-and-publishing` checks this gate).

### 6. Consistency QA

Contact-sheet all sprites of a set at gameplay size; check scale/pivot/
palette drift, silhouette readability at 50% size, colour-blind safety
(never hue-only distinctions for gameplay-critical classes). An independent
visual pass (not the asset author) at standard/full rigor.

## Gotchas

- **Style drift:** assets from different sessions/generators clash →
  cause: no locked bible/anchors → fix: bible + anchor comparison sheet.
- **Upscaled blur:** symptom soft sprites → cause: source smaller than
  display size or bilinear on pixel art → fix: nearest/budget rules per style,
  import settings recorded, screenshot proof.
- **Atlas bleeding:** edge pixels streak when mipmapped → fix: padding +
  extrude/clamp settings, test at minification.
- **Scale/pivot bugs:** sprite pops/shrinks in animation → fix: single unit
  convention + pivot standard, contact-sheet check.
- **Unlicensed surprise:** asset with no manifest row at release → fix:
  manifest gate in `qa`/release; CC0-first preference, CC-BY only with
  attribution wired.
- **Oversized textures:** build bloat/OGL memory warnings → fix: budget +
  platform compression, build-size report (`release-and-publishing`).

## Version notes

- Import/compression APIs and supported formats are engine+version specific
  (and build-flag specific, e.g. codecs) — record per-project settings in the
  manifest, verify against pinned engine docs. Reviewed 2026-12-28.

## Supporting files

- `templates/STYLE-BIBLE.md`, `templates/ASSET-MANIFEST.md`
- `references/IMPORT-CHECKLIST.md` — per-type import checks + QA rows.

## Definition of done

- [ ] Style bible + master anchors exist; placeholders labelled/greppable.
- [ ] Import settings recorded per type; in-engine screenshots at extremes pass.
- [ ] Budgets measured; provenance manifest complete for every non-original asset.
- [ ] Independent visual consistency pass done (standard/full) or deferred explicitly (minimal).
