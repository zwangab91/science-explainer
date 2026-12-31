#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 4 GB of disk.
# NO_APT=1      ffmpeg, g++, python3-venv, curl, unzip, xz and the browser's system libraries are already there
# NO_VOICE=1    leaves out the voice model (needed only for REMAKE=1)
# NO_BLENDER=1  leaves out Blender (needed only for REMAKE=1)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ python3-venv curl unzip xz-utils libegl1 libgl1 libxrender1 libxi6 libxkbcommon0 libsm6 libice6 libxxf86vm1 libxfixes3; }
sha256sum -c --quiet inputs.sha256
# Node 22 (Ubuntu's own is older)
export PATH=$ROOT/node-v22.24.0-linux-x64/bin:$PATH
case "$(node -v 2>/dev/null || true)" in v22.*) ;; *)
  get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz models/node.tar.gz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463; tar xzf models/node.tar.gz;; esac
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip
(cd src/film/web && npm ci)
[ -n "${NO_APT:-}" ] || (cd src/film/web && npx playwright-core install-deps chromium)
get https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg src/egg/wood.jpg 3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802
# Blender's Python package exists only for Python 3.13, so a private copy of 3.13.18 is fetched with uv
[ -x uv/bin/uv ] || { python3 -m venv uv; uv/bin/python -m pip install -q uv==0.14.0; }
[ -x venv/bin/python ] || UV_PYTHON_INSTALL_DIR=$ROOT/python uv/bin/uv venv -q --python-preference only-managed --python 3.13.18 venv
uv/bin/uv pip install -q --python venv/bin/python -r requirements.txt
[ -n "${NO_BLENDER:-}" ] || uv/bin/uv pip install -q --python venv/bin/python -r requirements-blender.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx src/tts/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin src/tts/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
