# PortMasterForwarder 1.3.2

PortMasterForwarder helps organize your PortMaster games into custom EmulationStation categories, with metadata, ratings, descriptions and artwork.

## What's New

* **Reuses what you already have:** when creating or updating a category, the app first imports the information and images already listed in the `ports` folder's own `gamelist.xml` (name, description, rating, release date, developer, publisher, genre, image, thumbnail and marquee). Only what is still missing is searched online. An image that is already set is never replaced, and the `ports` folder is only read, never modified. It can be switched off in Options.
* **Pick a picture from the `ports` folder:** choose the image of any game from the pictures found in the `ports` folder, best matches first. On Windows use **Ports images...**; on the gamepad use **Image from the games folder**.
* **Portuguese (Brazil):** the menus can now be shown in English or Português (Brasil). Choose the language in Options (Windows) or in the START menu (gamepad); it applies after a restart.
* **One code base for Knulli and dArkOS:** the app now detects the platform automatically.
* **Fixed:** PC and Android category icons with the Art Book Next theme on dArkOS / dArkOS RE. The icon list on dArkOS now shows only icons that the active theme really has.

## Available Editions

**Windows Edition**

* Desktop graphical interface.
* Organize and manage your PortMaster games.
* Easily manage custom EmulationStation categories.

**Knulli Edition**

* Gamepad-controlled interface.
* Designed for handheld devices running Knulli.
* Manage your game library directly from your device.

**dArkOS / dArkOS RE Edition (experimental)**

* Gamepad-controlled interface for handhelds running dArkOS or dArkOS RE.
* Adapted from a community build and checked against a diagnostic of a real dArkOS RE device.
* Installs pygame automatically on first run (needs Wi-Fi, one time only).

## Downloads

* Windows: `PortMasterForwarder.exe`
* Knulli: `PortMasterForwarder-1.3.2-knulli.zip`
* dArkOS / dArkOS RE: `PortMasterForwarder-1.3.2-darkos.zip`

Each file has a matching `.sha256` file for download verification.

## Compatibility

Developed and tested on **Knulli only**. dArkOS / dArkOS RE support was adapted from a community build and checked against a device diagnostic, but it has not been run on real hardware by the author, so please treat it as experimental. Compatibility with other firmware distributions has not been verified.

## Disclaimer

PortMasterForwarder is an independent community project and is not affiliated with or endorsed by PortMaster.
