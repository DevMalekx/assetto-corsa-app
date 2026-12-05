# Galaxy Skydomes - Assetto Corsa App

## Install
Copy `apps/python/GalaxySkydomes` into `<AC>/apps/python/`.

## Investigation findings (Stage 1)

- AC Python `ac` module exposes no sky cubemap/texture setter; there is no runtime sky swap API.
- CSP does not expose a Python/Lua-callable runtime sky texture reload for the main sky cubemap in the tested API surface; sky rendering is driven by `content/sky` assets and weather presets.
- Pure (LCS) manages sky via its own weather/sky presets and asset folders; custom sky textures are integrated through preset/asset configuration, not via a live app API.
- Therefore live switching while driving is NOT supported by available APIs. Claiming otherwise would be faking.

## Best safe alternative implemented
- Non-destructive backup of original `content/sky` on first apply.
- Staged copy of selected skydome files into `content/sky`.
- Restore Default reverts from backup.
- Config persists selection; auto-apply on next launch.
- No original game/Pure files are deleted; only `content/sky` is overwritten from backup-capable copies.

## In-game verification status
Could not verify in this environment (no Assetto Corsa runtime). Runtime behavior must be validated by the user following Stage 1 testing steps.

## Adding skydomes
Drop sky texture files into `skydomes/<id>/`. Expected: equirectangular/cubemap
files matching AC/CSP sky format (e.g. sky.dds). Update library.json for new entries.

## Config
Stored in `apps/python/GalaxySkydomes/config/settings.json`.
