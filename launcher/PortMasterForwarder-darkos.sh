#!/bin/bash
# PortMasterForwarder - gamepad GUI for dArkOS / dArkOS RE (ArkOS family) - experimental, not tested on real hardware by the author
# Install: copy THIS file and the PortMasterForwarder folder to /opt/system/Tools (Options > Tools shows it).
HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
DIR="$HERE/PortMasterForwarder"
export PORTMASTERFORWARDER_HOME="$DIR/data"
if ! mkdir -p "$PORTMASTERFORWARDER_HOME" 2>/dev/null || [ ! -w "$PORTMASTERFORWARDER_HOME" ]; then
  export PORTMASTERFORWARDER_HOME="$HOME/.config/PortMasterForwarder"
  mkdir -p "$PORTMASTERFORWARDER_HOME"
fi
LOG="$PORTMASTERFORWARDER_HOME/log.txt"
export PYTHONPATH="$DIR:$DIR/vendor:$PYTHONPATH"
export PYTHONDONTWRITEBYTECODE=1
export HOME="${HOME:-/home/ark}"
export TERM="${TERM:-linux}"

# controller mappings shipped with PortMaster (same ones the ports use)
for db in /opt/system/Tools/PortMaster/gamecontrollerdb.txt /roms/ports/PortMaster/gamecontrollerdb.txt /roms2/ports/PortMaster/gamecontrollerdb.txt; do
  [ -f "$db" ] && export SDL_GAMECONTROLLERCONFIG_FILE="${SDL_GAMECONTROLLERCONFIG_FILE:-$db}" && break
done

# keep the log small
[ -f "$LOG" ] && [ "$(stat -c %s "$LOG" 2>/dev/null || echo 0)" -gt 1000000 ] && : > "$LOG"

say() { echo "$*" >> "$LOG"; { printf '%s\n' "$*" > /dev/tty1; } 2>/dev/null; }

have_pygame() { python3 -c "import pygame" 2>/dev/null; }

if ! have_pygame; then
  # dArkOS / dArkOS RE do not ship pygame. One-time install from the Debian repositories (needs Wi-Fi).
  { printf '\033c' > /dev/tty1; } 2>/dev/null
  say "PortMasterForwarder: pygame is missing. Installing it (one time, needs Wi-Fi)..."
  if timeout 8 getent hosts deb.debian.org >/dev/null 2>&1; then
    export DEBIAN_FRONTEND=noninteractive
    {
      sudo -n apt-get update
      # --no-upgrade: never replace SDL libraries that the firmware already installed
      sudo -n apt-get install -y --no-upgrade python3-pygame python3-pil || sudo -n apt-get install -y --no-upgrade python3-pygame
    } 2>&1 | tee -a "$LOG" > /dev/tty1 2>/dev/null
  else
    say "No internet connection. Connect to Wi-Fi and open this tool again."
  fi
  if ! have_pygame; then
    say "pygame could not be installed. Run:  sudo apt-get install -y python3-pygame   (see README)."
    sleep 8
    exit 1
  fi
  { printf '\033c' > /dev/tty1; } 2>/dev/null
fi

exec python3 -m portmasterforwarder --gamepad >> "$LOG" 2>&1
