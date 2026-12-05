# Compatibility Notes

## CSP
Custom Shaders Patch renders sky from `content/sky` assets and weather preset data.
There is no documented Python app API to hot-swap the sky cubemap at runtime.

## Pure
Pure LCS uses weather/sky presets and its own asset pipeline. Custom skies are
added as presets/assets, not toggled live from an AC app.

## Conclusion
Live switching while driving is not technically supported. This app uses safe
file-based staging with backup/restore and persists selection for next session.