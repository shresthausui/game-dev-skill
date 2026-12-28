---
name: release-and-publishing
description: >
  Prepares shippable game builds: versioning, build matrix across platforms,
  packaging/signing/notarisation, store requirements (Steam/itch/desktop/
  mobile/web), credits and licence compliance, changelog/patch-notes, and
  hotfix/day-one-patch flow. Use when packaging a release, preparing a store
  page/build, cutting a version, or shipping a fix. Not for gameplay
  development (use game-development routing), performance work (use
  game-performance), or store marketing strategy beyond the page assets and
  compliance facts a build needs.
---

# Release & Publishing — a build a stranger can install, run, and trust

Release work is verification-heavy: the shipped artifact, not the dev
build, is the product. Version everything, test the artifact you upload,
and never publish by surprise — uploads/tags are explicit user actions.

## When to use

- Cutting a version, packaging for a store/platform, store-page assets.
- Changelog/patch notes, hotfix or day-one patch after release.

**Not this skill:** building features, perf optimisation, marketing
campaigns (store-page *facts/assets* needed by the build are in scope).

## Workflow

### 1. Version & scope freeze

Semver (or project scheme) decided: what's in this version, known issues
listed honestly, save-format compatibility stated (migrations tested per
`save-and-progression`). Tag only from a green gate.

### 2. Build matrix from the profile

Per platform: engine/version, build command (release config), output
artifact, signing identity where required. Build from clean/CI where
possible; record artifact hash/size. Test matrix rows for each shipped
target — untested platform = NOT ASSESSED, say so on the store page notes
internally, don't ship blind.

### 3. Artifact QA (the uploaded thing itself)

Fresh install/extract in a clean location (no dev files): launches, saves
to platform paths, uninstalls/updates cleanly, no debug panels/hooks,
no absolute dev paths in logs/assets, credits/licence files included
(`game-art-assets` manifest gate). Perf budget spot-check on target
(`game-performance`). Missing-asset/corrupt-save smoke on the artifact.

### 4. Store/platform compliance (verify current rules at ship time)

Checklist in `references/STORE-CHECKLIST.md` (Steam/itch/desktop/macOS
notarisation/mobile/web notes). Facts that change often — fees, review
requirements, tags/content rules, privacy disclosures — must be re-verified
against primary store docs on release day; this skill records *where to
check*, never remembered policy as fact.

### 5. Release notes

Changelog from commits/decisions since last tag, player-facing language,
known issues + workarounds, save-compatibility note. Patch notes shorter:
what changed for players, what to expect. Templates in `templates/`.

### 6. Publish (explicit user action)

Upload/commands per store (SteamPipe/butler/fastlane/… per `references/`),
beta branch first where available, verify live page/build loads, then
promote. Never auto-publish on a timer or from a test commit. Keep the
exact artifact + hashes until the version is superseded.

### 7. Hotfix / day-one patch

Repro from the shipped artifact → smallest fix → full gate + artifact QA
on affected platforms → version bump (patch) → notes stating what's fixed
and whether saves are affected. Day-one = same flow, expedited comms only.

## Gotchas

- **Dev-build ≠ shipped build:** debug hooks/panels/defines leak in →
  fix: clean release build + artifact smoke (§3).
- **Stale store facts:** remembered fees/rules from another year →
  fix: re-verify primary docs (§4); date the check in release notes (internal).
- **Unsigned rejection:** platform rejects late → fix: signing/notarisation
  as an early matrix row, test-runner build signed before content lock.
- **Missing attributions:** CC-BY assets without credits → fix: manifest
  gate (§3) blocks upload.
- **Save breakage in patch:** format change without migration → fix:
  version bump only with migration tests (`save-and-progression`).
- **Uploading from dirty tree:** unreproducible artifact → build clean,
  record tag + hash; never upload the only copy from a dirty checkout.

## Version notes

- Store requirements change frequently — every checklist item here is a
  *prompt to verify*, with the check date recorded in release notes.
  Engine export/packaging APIs are version-specific (adapter). Reviewed 2026-12-28.

## Supporting files

- `references/STORE-CHECKLIST.md` — per-store verification prompts.
- `templates/RELEASE-NOTES.md` — changelog + patch-notes format.

## Definition of done

- [ ] Version scoped; gate green on the exact tagged tree.
- [ ] Artifact QA passed per shipped platform (or NOT ASSESSED named).
- [ ] Licence/attribution + credits included; save compatibility stated.
- [ ] Notes published with the (user-approved) upload; artifact+hash retained.
