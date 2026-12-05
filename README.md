# Galaxy Skydomes - Assetto Corsa App

## Install
Copy `apps/python/GalaxySkydomes` into `<AC>/apps/python/`.

## How it works (honest limitations)
Assetto Corsa's Python app API does not expose runtime sky texture replacement.
This app performs file-based replacement of `content/sky/*` with the selected
skydome's files, backing up the original on first use. Restart the session (or
reload CSP sky) for changes to take full effect. Restore Default reverts files.

## Adding skydomes
Drop sky texture files into `skydomes/<id>/`. Expected: equirectangular/cubemap
files matching AC/CSP sky format (e.g. sky.dds). Update library.json for new entries.

## Config
Stored in `apps/python/GalaxySkydomes/config/settings.json`.
