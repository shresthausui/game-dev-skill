# Adapter: generic / custom engine

Use when no engine adapter matches (custom engine, unfamiliar stack, or a
small framework-free game).

## Method

1. Detect from manifests/build files: language, run command, test gate,
   entry point, layout. Record it in the project profile — this file becomes
   project-specific once filled (copy content into the game's docs, don't
   edit the suite copy per-project).
2. Map existing code onto the boundaries every specialist assumes:
   **rules (pure/testable) · engine adapters · presentation/UI · audio ·
   persistence**. Report violations as backlog, don't refactor on sight.
3. For any specialist task, pin API facts from the project's own headers/
   examples/docs — never from memory of a different engine version.
4. Headless checks first (unit tests, scripted runs), then runtime smoke
   with real input; label evidence per `CONVENTIONS.md`.

## Version notes

- Confidence: low until a project profile exists. Prefer asking one targeted
  question (which subproject/engine?) over guessing. Reviewed 2026-12-28.
