# dArkOS / dArkOS RE edition (experimental)

> **Status: experimental.** PortMasterForwarder was developed and **tested on Knulli only**. The dArkOS / dArkOS RE support was adapted from a community build and
> checked against a diagnostic of a real dArkOS RE device (R36S, Debian 13, kernel 4.4). The author has **not run it on that hardware**. Back up your cards and
> send `PortMasterForwarder/data/log.txt` if something fails. This is an independent project, not affiliated with PortMaster.

## Install
1. Download `PortMasterForwarder-<version>-darkos.zip` and unzip it.
2. Copy `PortMasterForwarder.sh` and the `PortMasterForwarder` folder to `/opt/system/Tools` (File Manager on the device, SCP/SFTP, or *Enable Remote Services*).
   If you copy from a PC to the EASYROMS card, the files show up in `/roms/tools`; move them to `/opt/system/Tools`.
3. Restart EmulationStation and open *Options > Tools > PortMasterForwarder*. On first run the launcher installs pygame with `apt` (Wi-Fi needed, one time).

## What differs from the Knulli edition
- **Profiles:** one code base, two profiles. The platform is detected automatically (`/userdata/roms` = Knulli, `/etc/emulationstation/es_systems.cfg` = dArkOS;
  on a desktop, the card layout `roms/ports` vs `ports`).
- **Folders:** the ports and roms folders are read from `es_systems.cfg` (`/roms2/ports` or `/roms/ports`).
- **Menus:** ArkOS has a single `es_systems.cfg`. The app writes its systems between `<!-- PMF BEGIN folder -->` and `<!-- PMF END folder -->` comments, makes a one-time
  backup (`es_systems.cfg.pmf-backup`) and only writes valid XML. Systems you made by hand are never touched without asking.
- **No reload call:** EmulationStation restarts when you quit the tool (or choose *Restart EmulationStation now*) if something changed.
- **Icons:** only icons that the ACTIVE theme really has are offered. With `es-theme-art-book-next-arkos` the logos are `_inc/systems/<key>.svg`: PC uses `pc`
  (`steam` has artwork but no logo there); Android keeps `android` (artwork only). Unknown keys fall back to `ports`.
- **Windows edition:** it can prepare forwarders and game lists on a dArkOS card, but it cannot edit `es_systems.cfg` (it lives on the system partition); run the
  gamepad edition on the console to install the category menus.

## Undo
*Remove my category menus* and *Remove my shortcuts* in the app, or restore the `.pmf-backup` file.
