# Capture recipes (target window only — never full desktop)

Contents: Rules · macOS · Generic fallback · Verification

## Rules (all platforms)

- Record only the game window. If only full-screen capture exists, keep the
  game frontmost the whole run and say so in the report; never capture
  unrelated windows/notifications.
- Before input/capture: activate the game, verify frontmost app + window
  title/process. After: verify artifact exists, non-empty, playable, right window.
- Name artifacts `YYYY-MM-DD_area_scenario_fps.mp4|mov|png`; store in the
  project's ignored evidence folder (e.g. `target/qa-evidence/<date>/`,
  `production/qa/evidence/`), link paths — never commit large videos.
- No permission/access → BLOCKED/NOT VERIFIED with manual steps. Never fake a pass.

## macOS window-only capture

```sh
# frontmost app (needs Automation permission)
osascript -e 'tell application "System Events" to get name of first process whose frontmost is true'

# find game window id (match by owner/title from the profile)
swift - <<'SWIFT'
import Cocoa
let opts = CGWindowListOption(arrayLiteral: .optionOnScreenOnly, .excludeDesktopElements)
if let info = CGWindowListCopyWindowInfo(opts, kCGNullWindowID) as? [[String: Any]] {
  for w in info {
    let owner = w[kCGWindowOwnerName as String] as? String ?? ""
    let name  = w[kCGWindowName as String] as? String ?? ""
    let num   = w[kCGWindowNumber as String] as? Int ?? 0
    print("\(num)\t\(owner)\t\(name)")
  }
}
SWIFT
screencapture -l<WINDOW_ID> -o <name>.png          # still
screencapture -v -V <seconds> -l<WINDOW_ID> <name>.mov  # clip
```

## Generic fallback

OBS/QuickTime window capture, engine screenshot APIs, or headless-browser
screenshots for web games. State the method + limits (emulated input ≠
physical device; windowed ≠ fullscreen performance) in every claim.
