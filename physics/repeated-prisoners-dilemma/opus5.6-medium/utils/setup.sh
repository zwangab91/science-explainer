#!/usr/bin/env bash
# Installs pinned packages and downloads what is not in the archive. Run once. Needs about 1.5 GB.
# System packages first (Ubuntu 24.04), as root:
#   apt-get install -y ffmpeg gcc gfortran make git curl unzip python3 python3-venv nodejs npm libnss3 libnspr4 libdbus-1-3 \
#     libatk1.0-0t64 libatk-bridge2.0-0t64 libatspi2.0-0t64 libx11-6 libxcomposite1 libxdamage1 libxext6 libxfixes3 libxrandr2 \
#     libgbm1 libxcb1 libxkbcommon0 libasound2t64
# We used Python 3.13 and Node 22 (see versions.txt). Set PYTHON=... to pick another Python.
#   NO_VOICE=1   skips the 350 MB voice model (the recorded narration is included)
#   SOURCES=1    also fetches the original tournament programs and the people models, needed only for REMAKE=1
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT"; mkdir -p tools
get(){ # url file sha256
  if [ -f "$2" ] && echo "$3  $2" | sha256sum -c --status; then return; fi
  curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c; }
[ -d tools/venv ] || "${PYTHON:-python3}" -m venv tools/venv
tools/venv/bin/pip install -q -r requirements.txt
(cd src/web && npm ci --no-audit --no-fund)
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip tools/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -d tools/chrome-headless-shell-linux64 ] || unzip -q tools/chrome.zip -d tools
if [ "${NO_VOICE:-0}" != 1 ]; then mkdir -p tools/models; K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $K/kokoro-v1.0.onnx tools/models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $K/voices-v1.0.bin tools/models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
if [ "${SOURCES:-0}" = 1 ]; then
  if [ ! -d tools/TourExec ]; then git clone -q https://github.com/Axelrod-Python/TourExec tools/TourExec; git -C tools/TourExec checkout -q 498b07394d215ce7d7df5bb7fd3aaa35eeda8317; fi
  B=https://raw.githubusercontent.com/microsoft/microsoft-rocketbox/0943055db6ec570bcef9f2c8b41c9e5467c808f9
  while read -r sum f; do mkdir -p "tools/rocketbox/$(dirname "$f")"; get "$B/$f" "tools/rocketbox/$f" "$sum"; done < src/rocketbox.sha256
fi
echo "setup done"
