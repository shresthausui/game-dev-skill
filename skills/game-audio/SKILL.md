---
name: game-audio
description: >
  Designs and implements game audio: event-driven SFX and music, synth-vs-file
  decisions, buses/mixing/ducking, loudness and variation, throttling, and
  mute/volume accessibility. Use when adding sounds or music, fixing silent or
  overloaded audio, or planning a sound bible. Not for the animation beats
  sounds sync to (use gameplay-animation-smoothness), asset licensing/process
  (use game-art-assets), or the gameplay events that trigger audio (use
  gameplay-engineering).
---

# Game Audio — events in, sound out, state never owned

Audio reacts to gameplay events; it never owns or mutates game state. If
audio is muted, missing, or delayed, the game must still communicate fully —
sound is a reward/clarity layer, never the only channel for critical feedback.

## When to use

- New SFX/music, adaptive music, mixing/volume problems, audio spam/silence bugs.
- Deciding synth (procedural) vs recorded/file assets, and formats/licensing needs.

**Not this skill:** animation timing the sound syncs to
(`gameplay-animation-smoothness`), whether an event exists
(`gameplay-engineering`), asset pipeline/licence paperwork (`game-art-assets` —
routing partner here).

## Workflow

### 1. Event inventory

List gameplay events needing sound (move, confirm, land, hit, reward tiers,
fail, UI) with frequency (per-frame-capable?) and criticality. One event
channel (`SfxEvent`-style) from systems → audio; audio registers all sounds
at startup before first use (no lazy-load pops on first play).

### 2. Synth vs files — decide per sound, record why

| | Procedural synth | Audio files |
| --- | --- | --- |
| Strengths | Zero assets/licence, tiny, tunable, deterministic | Rich/realistic, designer-controlled |
| Risks | Can sound cheap/annoying if naive; engine codec support varies | Size, licensing, import settings, missing-file failures |
| Fits | UI ticks, impacts, retro/kid-friendly SFX, placeholders→ship | Music, voice, ambience, hero sounds |

Check the *actual* build's codec support first (compiled-in formats differ —
a WAV-decoding path may not exist in a minimal build; in-memory PCM/synth
sources sidestep it). Fallback: ship silent-safe (game fully playable muted).

### 3. Mix architecture

Buses: master / music / sfx / ui (voice if any), each with volume in dB.
Duck music under critical SFX sparingly; cap polyphony; round-robin/pitch
vary repeated one-shots so DAS-style spam doesn't machine-gun. Throttle
per-event (e.g. bump sounds min-interval + max concurrent), shorten ticks
for high-frequency actions (move≈short+quiet).

### 4. Loudness & accessibility

Normalize/limit against clipping; loudness-match one-shots so rewards read
by tier without ear-splitting spikes. Separate volume sliders (master/music/
sfx) persisted via settings (`save-and-progression`); instant mute; never
autoplay-audio surprises on menus. Pair critical audio cues with visual ones.

### 5. Music (when in scope)

Loop points verified seamless (crossfade/click-check at loop seam), adaptive
layers keyed to game state (menu/explore/tension) with stated transition
rules, restart must not stack duplicate tracks (despawn/replace previous).
Streaming vs memory-loaded by size; pause/focus-loss ducking stated.

### 6. Verify

Startup smoke with clean audio logs (no pops/panics/missing-source errors);
drive-by exercising every event once; spam test (hold direction, rapid
events) for throttling; mute/volume persistence test. Listening *quality*
is a human playcheck — label it, never claim it from logs.

## Sound bible (template)

`templates/SOUND-BIBLE.md`: palette (synth timbres/materials), loudness
targets, per-tier event bundles, licensing for any files. One per project;
audio changes that break the bible need a bible update same-task.

## Gotchas

- **First-play pop/silence:** sound generated/loaded lazily → fix: register
  all sources at startup, play nothing before ready (or silent-safe).
- **Codec assumption:** file format not compiled into this build → symptom
  silent/errors only at runtime → fix: check build features, use synth/in-
  memory sources or add codec deliberately (dependency approval).
- **Spam stacks:** DAS/move ticks pile up → fix: per-event throttle +
  duration caps + polyphony cap.
- **Restart doubles music:** old track not despawned → fix: single music
  voice ownership, replace on scene/state change.
- **Loudness spikes:** one reward deafens → fix: limiter/normalize per bus
  in dB, tier-based gain staging.
- **Audio owns state:** muted game changes behaviour → fix: audio subscribes
  to events; delete any state reads in audio layer.

## Version notes

- Engine audio APIs/codecs vary by version/build flags — verify against the
  pinned build (adapter), especially streaming formats and synth options.
  Worked example: startup-generated synth SFX via in-memory sources with
  throttled `SfxEvent` channel (see `references/examples-blocky.md`).
  Reviewed 2026-12-28.

## Supporting files

- `templates/SOUND-BIBLE.md`
- `references/examples-blocky.md` — procedural synth SFX pattern + lessons.

## Definition of done

- [ ] Event inventory covered; buses + dB gains + throttles stated.
- [ ] Synth/file choice per sound recorded; build codec support verified.
- [ ] Mute/volumes persist; muted game fully playable/understandable.
- [ ] Runtime drive-by clean logs; listening quality labelled as human playcheck.
