#!/bin/bash
# Installs the pinned packages and downloads the voice model and the browser. Run once.
# Needs: Ubuntu 24.04 (x86-64), Python 3.13, Node 22, ffmpeg 6.1, curl, unzip. WITH_CHECK=1 also fetches the speech checker (asr.py).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
PY=${PYTHON:-python3.13}
[ -x venv/bin/python ] || $PY -m venv venv
venv/bin/pip install -q --no-deps -r requirements.txt
(cd src/app && npm ci --ignore-scripts --no-audit --no-fund)
get(){ # file sha256 address
  mkdir -p "$(dirname "$1")"
  echo "$2  $1" | sha256sum -c --status 2>/dev/null || curl -fL --retry 3 -o "$1" "$3"
  echo "$2  $1" | sha256sum -c; }
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 $K/kokoro-v1.0.onnx
get models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d $K/voices-v1.0.bin
get models/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802 https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip
[ -x browser/chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -qo models/chrome.zip -d browser
if [ "${WITH_CHECK:-0}" = 1 ]; then
  get models/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
  mkdir -p src/asr && tar xjf models/whisper.tar.bz2 -C src/asr
fi
echo "Setup finished. The browser may also need the system libraries that Chromium lists as its dependencies."
