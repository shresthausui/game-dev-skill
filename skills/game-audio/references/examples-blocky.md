# Worked example: procedural synth SFX (BLOCKY ADVENTURE)

Extracted 2026-12-28 from a Bevy minimal-build project. Pattern, not constants.

- **Problem found:** WAV decoding wasn't compiled into the build (only vorbis)
  and the alternative codec crate was unavailable offline.
- **Solution:** custom in-memory PCM synth source (startup-generated tones/
  noise/arpeggios with envelopes, seeded deterministic noise), registered as
  audio sources before first use; no audio files ship.
- **Channel:** gameplay emits a throttled sound-event channel (move tick
  short/quiet, bump throttled, rotate/lock/drop/hold/clear-by-lines/Tetris/
  level-up/game-over). Audio owns no game state; cleanup via despawn-on-finish
  playback settings (no entity leaks).
- **Verification:** pure synth helpers unit-tested (lengths, envelope decay,
  deterministic noise, sound selection by clear size); live drive-by with
  clean stderr. Listening quality/balance explicitly left as human playcheck.
- **Lesson:** verify codec/build support *before* choosing file-based audio;
  synth-first is a legitimate shipping strategy, not just a placeholder.
