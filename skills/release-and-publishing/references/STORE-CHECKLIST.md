# Store / platform verification prompts

> Re-verify every item against primary store/platform docs on release day.
> Record check date + source in internal release notes. Nothing here is
> remembered policy.

## All stores

- [ ] Build/version uploaded is the tagged, gate-green artifact (hash recorded).
- [ ] Age/rating questionnaire, content descriptors, data/privacy disclosures current.
- [ ] Credits + third-party licence attributions included (asset manifest gate).
- [ ] Save location/permissions behaviour matches platform rules (no writes to install dir).

## Steam

- [ ] SteamPipe depots + `app_build` scripts; beta branch tested before SetLive.
- [ ] Store page assets (capsule sizes/localisation), Coming Soon→release review lead time checked.
- [ ] Achievements/Cloud decisions (even if "not used") configured deliberately.

## itch.io

- [ ] `butler push` channel naming, platform tags, HTML5 embed sizing tested.
- [ ] `--userversion`/channel versioning consistent with changelog.

## Desktop (macOS/Windows/Linux direct)

- [ ] Signing/notarisation (macOS), SmartScreen/reputation (Windows) expectations set.
- [ ] Clean-machine install/run/uninstall tested; auto-update story stated (none is fine).

## Mobile

- [ ] Signing keys backed up (loss = can't update); target API/OS floors current.
- [ ] Data-safety/privacy sections match actual SDKs/permissions in build.

## Web

- [ ] HTTPS/hosting headers (COOP/COEP if threads/WASM needs), asset caching/versioning.
- [ ] Browser matrix tested (sizes, touch, keyboard focus loss).
