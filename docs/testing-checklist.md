# Testing checklist (to run when local AC access is available)

## Stage 1 core
1. Install app into `apps/python/GalaxySkydomes`.
2. Launch AC driving session.
3. Apply a custom galaxy skydome.
4. Verify sky changes in-game.
5. Switch between at least 3 skydomes.
6. Restart game; verify selection persists.
7. Check rendering distortion/performance.
8. Restore Default; verify original sky returns.

## Integration verification
- Confirm exact CSP/Pure files from `docs/integration-files.md`.
- Confirm whether restart is required.
- Confirm no permanent overwrite (backup present).