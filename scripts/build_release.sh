#!/bin/bash
# Builds the two handheld packages into <outdir> (default: dist):
#   PortMasterForwarder-<version>-knulli.zip   - holds a "roms" folder: merge it onto the SHARE partition of the SD card
#   PortMasterForwarder-<version>-darkos.zip   - dArkOS / dArkOS RE: PortMasterForwarder.sh + PortMasterForwarder/ + README.txt
#                                                (copy to /opt/system/Tools)
# Each zip gets a .sha256 file. The Windows .exe is built separately (packaging/build_exe.bat or the GitHub workflow).
set -e
cd "$(dirname "$0")/.."
OUTDIR="${1:-dist}"
VER=$(python3 -c "import re;print(re.search(r'\"([^\"]+)\"',open('src/portmasterforwarder/__init__.py').read().split('__version__')[1]).group(1))")
mkdir -p "$OUTDIR"; OUTDIR="$(cd "$OUTDIR" && pwd)"
STAGE="$(mktemp -d)"; trap 'rm -rf "$STAGE"' EXIT

pack() {  # pack <stage dir> <zip name> <top-level entries...>
  local dir="$1" zip="$2"; shift 2
  rm -f "$OUTDIR/$zip" "$OUTDIR/$zip.sha256"
  python3 - "$dir" "$OUTDIR/$zip" "$@" <<'PY'
import os, sys, zipfile
root, out, tops = sys.argv[1], sys.argv[2], sys.argv[3:]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for top in tops:
        base = os.path.join(root, top)
        files = [base] if os.path.isfile(base) else [os.path.join(d, f) for d, _, fs in os.walk(base) for f in sorted(fs)]
        for f in sorted(files):
            info = zipfile.ZipInfo.from_file(f, os.path.relpath(f, root).replace(os.sep, "/"))
            info.compress_type = zipfile.ZIP_DEFLATED
            if f.endswith(".sh"):
                info.external_attr = (0o755 & 0xFFFF) << 16     # keep launchers executable
            with open(f, "rb") as fh:
                z.writestr(info, fh.read())
PY
  ( cd "$OUTDIR" && sha256sum "$zip" > "$zip.sha256" )
  echo "Built $OUTDIR/$zip"
}

# the handheld editions need neither the desktop (tkinter) front-end nor the Windows icon
copy_core() {  # copy_core <dest dir that will hold the portmasterforwarder package> <extras dest>
  mkdir -p "$1" "$2"
  cp -r src/portmasterforwarder "$1/"
  cp LICENSE "$1/"
  cp extras/McpeLauncher.sh "$2/"
  rm -f "$1/portmasterforwarder/app.py" "$1/portmasterforwarder/assets/icon.ico"
  find "$1" -name __pycache__ -prune -exec rm -rf {} +
}

# ---- Knulli
K="$STAGE/knulli"; T="$K/roms/tools"
mkdir -p "$T"
cp launcher/PortMasterForwarder.sh "$T/"
copy_core "$T/PortMasterForwarder" "$T/PortMasterForwarder/extras"
chmod +x "$T/PortMasterForwarder.sh"
pack "$K" "PortMasterForwarder-$VER-knulli.zip" roms

# ---- dArkOS / dArkOS RE
A="$STAGE/darkos"
mkdir -p "$A"
cp launcher/PortMasterForwarder-darkos.sh "$A/PortMasterForwarder.sh"
cp launcher/README-darkos.txt "$A/README.txt"
copy_core "$A/PortMasterForwarder" "$A/PortMasterForwarder/extras"
chmod +x "$A/PortMasterForwarder.sh"
pack "$A" "PortMasterForwarder-$VER-darkos.zip" PortMasterForwarder.sh README.txt PortMasterForwarder
