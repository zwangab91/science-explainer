#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1.5 GB of disk.
# NO_APT=1    leaves out the system packages, if they are already there (list below)
# NO_VOICE=1  leaves out the voice model (needed only for REMAKE=1)
# PYTHON=...  Python to use, 3.12 or newer. The film was made with 3.13.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ curl python3-venv libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri; }
sha256sum --quiet -c inputs.sha256
PYTHON=${PYTHON:-$(command -v python3.13 || command -v python3)}
[ -x venv/bin/python ] || "$PYTHON" -m venv venv
venv/bin/python -m pip install -q -r requirements.txt
g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC src/pt.cpp -o src/pt.so   # the ray tracer
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
