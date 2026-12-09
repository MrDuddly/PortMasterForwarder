# PortMasterForwarder 1.3.1

> **Tested on Knulli only** (Anbernic RG35XX H). Other firmware and devices are untested - back up your SD card first.
> **Independent project - not affiliated with PortMaster.**

## Downloads
- `PortMasterForwarder-1.3.1-knulli.zip` - **gamepad edition** for the handheld. Unzip it and copy the `roms` folder to the SHARE partition (merge), then
  *Menu > Game Settings > Update Gamelists*. It appears under **Tools**.
- `PortMasterForwarder.exe` - **Windows edition** (not code-signed; Windows SmartScreen may warn: *More info > Run anyway*).
- `*.sha256` - checksums (`certutil -hashfile PortMasterForwarder.exe SHA256`).

## What's new
- **Gamepad edition**: runs on the console from *Tools*, controlled with the console buttons (on-screen keyboard, categories, presets, per-block sources, fetch / pin / clear).
- **Remove what you no longer want**: *Remove forwarder* (the game stays), *Delete game* (never deletes the game's data folder) and *delete categories*
  (optionally also their game lists and images). Always asked first; hand-made files are never deleted without permission.
- Edit a category's name and icon; category folders created by hand are discovered automatically.
- Saving a single game rewrites its metadata with the values you typed or fetched.
- 8-bit CRT look, image preview, left-stick navigation, many stability fixes.

## Updating
- **Windows:** replace the `.exe`. Settings in `%APPDATA%\PortMasterForwarder` are kept.
- **Knulli:** copy the `roms` folder from the zip over the old one (merge). Settings in `roms/tools/PortMasterForwarder/data/` are kept.

Full details: [CHANGELOG.md](../CHANGELOG.md).
