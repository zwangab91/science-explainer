#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1.5 GB of disk.
# Set NO_APT=1 if ffmpeg, python3-venv, curl, unzip, xz and Chrome's system libraries are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip xz-utils; }
case "$(node -v 2>/dev/null || true)" in v22.*) ;; *) # another node, or none: fetch the version the film was made with
  get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz models/node.tar.gz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463
  [ -x node/bin/node ] || { mkdir -p node; tar xzf models/node.tar.gz -C node --strip-components=1; }; export PATH="$ROOT/node/bin:$PATH";; esac
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip
(cd src && npm ci)
[ -n "${NO_APT:-}" ] || (cd src && npx playwright-core install-deps chromium)
get https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg src/tex/wood.jpg 3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802
sha256sum -c inputs.sha256
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
