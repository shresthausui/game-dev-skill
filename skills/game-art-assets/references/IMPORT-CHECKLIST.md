# Import & asset QA checklist

Contents: Sprites/textures · Audio files · Fonts · Sets

## Sprites/textures

- [ ] Source size ≥ display size at max zoom; filtering matches style (nearest for pixel art).
- [ ] Colour space correct (sRGB colour vs linear data/masks).
- [ ] Pivot/anchor per standard; nine-slice borders where panels stretch.
- [ ] Atlas: padding/extrusion vs bleeding tested at minified size.
- [ ] Compression/platform format per budget; texture memory measured.

## Audio files

- [ ] Format actually supported by this build (check features/codecs first).
- [ ] Mono for spatial/SFX where engine expects it; loop points click-free.
- [ ] Loudness normalized; licence row in manifest + sound bible.

## Fonts

- [ ] Licence allows embedding/distribution; subsetting doesn't drop needed glyphs.
- [ ] Fallback font for missing glyphs (localisation/emojis) doesn't break layout.

## Sets (contact-sheet QA)

- [ ] All frames/variants at gameplay size: scale, pivot, palette, silhouette consistent.
- [ ] Smallest-size readability + colour-vision check for gameplay classes.
- [ ] Independent reviewer pass (standard/full) recorded.
