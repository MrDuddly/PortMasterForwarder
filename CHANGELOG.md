# Changelog

All notable changes are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [1.3.2]
### Added
- **Reuse what the ports folder already knows.** In the default mode ("Complete only what is missing") APPLY first imports, from the ports folder's own
  `gamelist.xml`, every field the category entry still lacks (name, description, rating, release date, developer, publisher, genre) and copies its pictures
  (image, thumbnail, marquee) into the category's `images` folder; only what is still missing is searched online. An image that is already set is never
  replaced, pinned fields and "Replace"/"Keep" keep their old behaviour, the ports folder is only read, and non-standard genres or a rating of 0 are ignored.
  Switch it off in Options (Windows) or the START menu (gamepad).
- **Pick a picture from the ports folder.** Windows: **Ports images...** next to the image source (thumbnails, best match first). Gamepad: *Image from the games
  folder* on the game screen (preview, A chooses, B goes back). It searches the folder itself and `images`, `media/images`, `downloaded_images`, ... and stores the choice as a local image.
- **Languages.** English (default) and Portuguese (Brazil); *Language* in Options (Windows) and in the START menu (gamepad), applied after a restart.
  Translations live in `locales/pt-BR.json`; strings without a translation stay in English.
- **dArkOS / dArkOS RE (experimental).** One code base now holds the Knulli and the ArkOS-family profiles and picks one automatically
  (`/userdata/roms` = Knulli, `/etc/emulationstation/es_systems.cfg` = dArkOS, or the SD card layout on a desktop). `scripts/build_release.sh` builds
  `...-knulli.zip` and `...-darkos.zip`. The dArkOS package was adapted from a community build and checked against a device diagnostic; it has not been run on real hardware by the author.
### Fixed
- **PC and Android icons with the ArkOS "Art Book Next" theme.** That theme keeps its logos in `_inc/systems/<key>.svg`; the old lookup did not understand the layout and kept
  `steam`, which has no logo there. The icon is now resolved against the ACTIVE theme (PC uses `pc`; unknown keys fall back to `ports`) and the icon lists on dArkOS show only icons the theme has.
  The theme has artwork but no logo for `android`, so Android keeps its own artwork.
### Changed
- The compatibility notice says: tested on Knulli only; dArkOS / dArkOS RE is experimental.

## [1.3.1]
### Added
- **Gamepad edition**: a pygame interface that runs on the handheld from `roms/tools` and is driven by the console buttons (on-screen keyboard, categories, presets,
  per-block sources, fetch / pin / clear, save a single game). Built as `PortMasterForwarder-<version>-knulli.zip` (`scripts/build_release.sh`).
- Category folders created by hand (for example `portandroid`) are discovered automatically; hand-made shortcuts count as categorized and are never overwritten.
- Nintendo 3DS in the icon list; EmulationStation is reloaded after APPLY on the handheld.
- `python -m portmasterforwarder --gamepad | --desktop`; `docs/GAMEPAD.md` and a Portuguese README.
- Gamepad UI: 8-bit CRT look in the logo's colors (pixel borders, scanlines), game image preview next to the list, button guide at the bottom,
  left analog stick navigation, fullscreen forced on Linux handhelds.
- **Saving a single game rewrites existing metadata** with the values you typed or fetched (global APPLY still only fills gaps).
- Edit a category's **name and icon** (Menu > Edit categories); the folder never changes, so shortcuts keep working.
- **Remove things safely** (both editions): *Remove forwarder* (deletes only the launcher PortMasterForwarder created, its list entry and screenshot; the game stays),
  *Delete game* (deletes the game's script in `roms/ports` plus its forwarders; the game's data folder is never deleted) and **delete categories**
  (menu entry and our launchers; optionally also the category's game list and images). Removed category folders are remembered so they are not discovered again.
  Hand-made launchers and menu files are never deleted without explicit permission.
### Fixed
- Crash when creating a category with **X**; a failed background job no longer reports "Applied" and **B** cancels a stuck job.
- On-screen keyboard overflow on narrow screens (accented letters added); the game screen scrolls on small screens; `gamelist.xml` is no longer re-parsed every frame.
### Changed
- Both editions share one `core.py`/`meta.py`. The MCPE launcher now lives in `extras/`.
- The release workflow publishes the Windows `.exe` and the Knulli zip together.

## Development history (internal numbering used before the GitHub releases)

### 1.2.0
First public build, published as **PortMasterForwarder** (during private development the tool was called "Knulli Categorias" and later "PortForwarder").
### Added
- One shortcut per MCPE Launcher version found in `roms/ports/mcpe_launcher/versions/` (option "One shortcut per MCPE version"). Needs a McpeLauncher.sh that accepts the version as its first argument. Not verified on hardware.
- Standalone Windows executable (`PortMasterForwarder.exe`) with `--version` and `--self-test` flags, built by a GitHub Actions workflow.
- Project logo, application icon and Windows version information.
- Clear independence notice: the project is **not affiliated with the PortMaster project** (README, About window, footer, `docs/INDEPENDENCE.md`).
- *Tested on Knulli only* notice in the app and the documentation.
- Open-source repository layout (`src/portmasterforwarder` package, tests, docs, CI and release workflows) under the MIT license.
- Inline block editor (one block per metadata field with its own source, *Fetch* button and your own value) with a live preview; presets; "+ New category...".
- Standardized genres (exactly one of 15), gameplay-only English descriptions, multi-signal ratings and an optional AI evaluation.
- Platform profiles (`PROFILES`) so other EmulationStation-based systems can be added; Knulli is the default.
### Compatibility with earlier private builds
- Settings from `portforwarder.json` / `knulli_categorias.json` (next to the program or in `%APPDATA%\\PortForwarder`) are imported once.
- Launchers and system files created by earlier builds are recognized, so *Undo everything* still removes them.
