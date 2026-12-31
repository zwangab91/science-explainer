#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 3 GB of disk.
# NO_APT=1   leave out the system packages (ffmpeg, g++, Mesa, python3-venv, curl, unzip, Chrome's libraries), if they are already there
# NO_VOICE=1 leave out the voice model (needed only for REMAKE=1)
# PYTHON=... the Python to use. The film was made with 3.13; bpy 5.3.1 (needed only to remake the still pictures) exists for 3.13 only.
# Node 22 must already be installed.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ libgomp1 libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri python3-venv curl unzip libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6; }
sha256sum -c --quiet inputs.sha256; echo "included files: OK"
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip
(cd src/web && npm ci)
[ -n "${NO_APT:-}" ] || (cd src/web && npx playwright-core install-deps chromium)
PY=${PYTHON:-$(command -v python3.13 || command -v python3)}
"$PY" -m venv venv
if "$PY" -c 'import sys;sys.exit(sys.version_info[:2]!=(3,13))'; then venv/bin/python -m pip install -q -r requirements.txt
else echo "Python is not 3.13: leaving out bpy, so the still pictures can't be remade (they are included)"; grep -v ^bpy requirements.txt > models/req.txt; venv/bin/python -m pip install -q -r models/req.txt; fi
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
./build.sh prepare
echo "setup finished"
