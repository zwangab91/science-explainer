#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Run once: bash setup.sh
#   NO_APT=1    skip the system packages (ffmpeg, python3-venv, curl, unzip and the browser's libraries are already there)
#   NO_VOICE=1  skip the voice model (needed only for REMAKE=1)
#   WITH_CHECK=1  also fetch the speech checker used by src/asr.py and src/asrmix.py
#   PYTHON=python3.13  choose the Python. The film was made with 3.13.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip xz-utils libnss3 libnspr4 libatk1.0-0t64 libatk-bridge2.0-0t64 libdbus-1-3 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2t64 libatspi2.0-0t64; }
case "$(node -v 2>/dev/null || true)" in v22.*) ;; *)
  get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz models/node.tar.gz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463
  [ -x node/bin/node ] || { mkdir -p node; tar xzf models/node.tar.gz -C node --strip-components=1; }; export PATH="$ROOT/node/bin:$PATH";; esac
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x browser/chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -qo models/chrome.zip -d browser
(cd src/web && npm ci --ignore-scripts --no-audit --no-fund)
sha256sum -c inputs.sha256
if [ -z "${NO_VOICE:-}" ]; then
  [ -x venv/bin/python ] || "${PYTHON:-python3}" -m venv venv
  venv/bin/pip install -q -r requirements.txt
  K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $K/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $K/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
if [ -n "${WITH_CHECK:-}" ]; then venv/bin/pip install -q sherpa-onnx==2.0.4
  get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 models/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542
  tar xjf models/whisper.tar.bz2 -C models; fi
echo "setup finished"
