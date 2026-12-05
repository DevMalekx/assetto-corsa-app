# Exact CSP and Pure integration files (candidates, unverified)

## Assetto Corsa base
- `content/sky/` — main sky cubemap/textures (e.g. `sky.dds`, `clouds.dds`, related files).
- `content/sky/` backup target: store original under app `config/sky_default_backup/`.

## CSP (Custom Shaders Patch)
- CSP configuration root (varies by install): `cfg/extension/` or `Documents/Assetto Corsa/cfg/extension/`.
- CSP weather presets: `extension/weather/` or `content/weather/` (version-dependent).
- CSP may reference sky cubemaps from `content/sky` and weather `.ini` files.

## Pure (Pure Weather System / LCS)
- Pure app: `apps/python/Pure/` (if installed).
- Pure configuration: `Documents/Assetto Corsa/cfg/pure/` or `apps/python/Pure/config/` (version-dependent).
- Pure weather presets and sky references under `content/weather/` or Pure's own asset folders.

## Required verification on local PC
1. Confirm exact paths for installed CSP and Pure versions.
2. Confirm which files constitute the active sky cubemap.
3. Confirm whether CSP/Pure hot-reload sky at runtime or require session restart.
4. Confirm no original files are overwritten permanently (backup/restore works).

Status: unverified in this environment.