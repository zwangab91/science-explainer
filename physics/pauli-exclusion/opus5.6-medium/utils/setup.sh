#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2 GB of disk.
#   NO_APT=1     if ffmpeg, g++, curl and python3-venv are already there
#   NO_VOICE=1   leaves out the voice model (needed only for REMAKE=1)
#   PYTHON=...   which Python to use (the film was made with 3.13)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ python3-venv curl libgl1 libegl1 libfontconfig1; }
sha256sum -c --quiet inputs.sha256 && echo "included files: OK"
"${PYTHON:-python3}" -m venv venv; venv/bin/python -m pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then venv/bin/python -m pip install -q -r requirements-voice.txt
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx src/tts/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin src/tts/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC src/ring.cpp -o src/ring.so
echo "setup finished"
