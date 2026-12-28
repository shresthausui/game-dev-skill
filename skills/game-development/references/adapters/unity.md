# Adapter: Unity (detection-first stub)

Read when profile detects `Assets/` + `ProjectSettings/ProjectVersion.txt`.

## Detect

- Pinned version from `ProjectVersion.txt` (LTS vs tech-stream matters for APIs).
- Packages from `Packages/manifest.json` (Input System vs legacy Input,
  URP/HDRP, Addressables, UI Toolkit vs uGUI) — never assume defaults.
- `.meta` files are load-bearing GUIDs: never delete/rename assets without
  moving `.meta` with them; script changes require recompile (batchmode/dotnet).

## Gate / checks (adapt to profile)

- Compile: Unity batchmode or `dotnet build` for the generated solution.
- Tests: EditMode/PlayMode test runner CLI where licensed/scripted.
- If Unity CLI is unavailable, record BLOCKER — do not claim compile-verified.

## Boundaries to map

MonoBehaviours as thin adapters over plain C# rules where feasible;
ScriptableObject assets for shared config/data; UnityEvents avoided for
gameplay-critical paths (prefer explicit C# events/methods). Hot-path
allocation discipline (`Update`/`FixedUpdate`).

## Version notes

- Stub: expand with pinned-version patterns before implementation tasks.
  Last reviewed 2026-12-28.
