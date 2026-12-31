#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2 GB of disk.
# Needs Node 22 (npm) and Python 3.12 or newer (the film used 3.13: PYTHON=python3.13 ./setup.sh).
# NO_APT=1    leaves out the system packages: ffmpeg, python3-venv, curl, unzip and the libraries the browser needs.
# NO_VOICE=1  leaves out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; echo "$3  $2" | sha256sum -c --status 2>/dev/null || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip; }
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x browser/chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip -d browser
(cd src/web && npm ci --ignore-scripts --no-audit --no-fund)
sha256sum -c --quiet inputs.sha256 && echo "inputs: OK"
[ -x venv/bin/python ] || ${PYTHON:-python3} -m venv venv
venv/bin/pip install -q --no-deps -r requirements.txt
[ -n "${NO_APT:-}" ] || $S venv/bin/python -m playwright install-deps chromium
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
