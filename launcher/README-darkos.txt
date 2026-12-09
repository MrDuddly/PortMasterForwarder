PortMasterForwarder 1.3.2 - dArkOS / dArkOS RE (ArkOS family)  -  EXPERIMENTAL
==============================================================================

PortMasterForwarder is an independent project. It is NOT affiliated with, endorsed by or related to PortMaster.
It was developed and tested on Knulli only. This dArkOS / dArkOS RE package was adapted from a community build and checked
against a diagnostic of a real dArkOS RE device (R36S), but the author has not run it on that hardware: expect rough edges.
If something fails, send PortMasterForwarder/data/log.txt (or ~/.config/PortMasterForwarder/log.txt).

INSTALL / INSTALAR
1. Copy  PortMasterForwarder.sh  and the folder  PortMasterForwarder  to  /opt/system/Tools
   (File Manager on the device, SCP/SFTP, or "Enable Remote Services").
   Pt-BR: copie o arquivo e a pasta para /opt/system/Tools. Se copiar pelo PC para a particao EASYROMS, ela aparece em
   /roms/tools - mova de la para /opt/system/Tools.
2. Restart EmulationStation. Open  Options > Tools > PortMasterForwarder.
3. First run: the launcher installs pygame with apt (needs Wi-Fi, one time only). By hand (SSH):
   sudo apt-get install -y --no-upgrade python3-pygame python3-pil

WHAT IS DIFFERENT FROM THE KNULLI EDITION
- Folders: found automatically (/roms2/ports or /roms/ports) by reading es_systems.cfg. Shortcuts use the real path.
- Menus (categories): ArkOS has ONE es_systems.cfg. The app inserts its systems between
  "<!-- PMF BEGIN folder --> ... <!-- PMF END folder -->" comments. Systems you made by hand are never touched without asking.
  One-time backup: /etc/emulationstation/es_systems.cfg.pmf-backup. The file is only written if the XML is valid.
- No "reload" call: when you quit the tool (or choose "Restart EmulationStation now") EmulationStation restarts if something changed.
- Icons: only icons the ACTIVE theme really has are offered. With Art Book Next (ArkOS) PC uses "pc"; Android uses "android"
  (that theme has only the artwork file for it). Change it in "Edit categories > Icon".
- Metadata: info and images already listed in the ports folder's own gamelist.xml are reused before searching the internet.
  Menu "Reuse info and images from the ports list" turns it off. You can also pick a picture from the ports folder per game.
- Language: START menu > Language (English / Portugues do Brasil). Applies after restarting the tool.
- System command: sudo perfmax ... ; %ROM% ; sudo perfnorm (same as the ArkOS "ports" system).

UNINSTALL / DESINSTALAR
- In the app: "Remove my category menus" and "Remove my shortcuts". Or restore the .pmf-backup file.
