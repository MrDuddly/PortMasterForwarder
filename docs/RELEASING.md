# Releasing

The Release workflow runs when you push a version tag (`1.3.2` or `v1.3.2`). It checks that the tag equals `__version__`, runs the tests, builds `PortMasterForwarder.exe`
on Windows and the Knulli and dArkOS zips on Ubuntu, and publishes them all (with SHA-256 files) on the GitHub release page.

## Publishing an update (example: 1.3.2)
1. Make sure `__version__` in `src/portmasterforwarder/__init__.py` and the top section of `CHANGELOG.md` say the new version (a test checks that they agree).
2. Run `python -m unittest discover -s tests` and `ruff check src tests`.
3. Commit and push to `main`:
   ```bash
   git add -A && git commit -m "Release 1.3.2" && git push origin main
   ```
4. Tag and push the tag (this starts the workflow):
   ```bash
   git tag -a 1.3.2 -m "PortMasterForwarder 1.3.2" && git push origin 1.3.2
   ```
5. Watch *Actions > Release*. When it finishes, open *Releases*: the assets are `PortMasterForwarder.exe`, `PortMasterForwarder.exe.sha256`,
   `PortMasterForwarder-1.3.2-knulli.zip`, `PortMasterForwarder-1.3.2-darkos.zip` and their `.sha256` files. Edit the notes if you want.
6. Download the exe once on a clean Windows machine and the Knulli zip on a handheld before announcing it.

## If something fails
- Fix the problem, then move the tag: `git tag -d 1.3.2 && git push origin :refs/tags/1.3.2`, commit the fix and repeat step 4.
- Manual fallback: build on Windows with `packaging\build_exe.bat` and `bash scripts/build_release.sh`, then attach the files to the release by hand.

## First-time repository setup
- Set the repository description and topics (`knulli`, `emulationstation`, `portmaster`, `retro-handheld`).
- Add the CI badge if you like: `https://github.com/<user>/<repo>/actions/workflows/ci.yml/badge.svg`.
- Enable *Private vulnerability reporting* (Settings > Code security) so that [SECURITY.md](../SECURITY.md) works.
- Keep the "tested on Knulli and dArkOS RE" notice until other platforms are verified by someone with the hardware.

## Publishing without git (drag and drop on github.com)
The browser upload ignores hidden items, so `.github/` (workflows), `.gitignore`, `.gitattributes` and `.editorconfig` do not get uploaded. Create the workflows with
*Add file > Create new file*, typing `.github/workflows/release.yml` (and `ci.yml`) as the name and pasting the contents. Without the workflows the Actions never run:
build the files yourself (`scripts/build_release.sh`, `packaging/build_exe.bat`) and attach them to the release by hand.
