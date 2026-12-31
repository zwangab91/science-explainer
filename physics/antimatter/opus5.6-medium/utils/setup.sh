#!/bin/bash
# Ubuntu 24.04, x86_64. Needs Python 3.13 (set PYTHON=/path/to/python3.13 if it is not on the path).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT"
if [ "${SKIP_APT:-0}" != 1 ]; then S=""; [ "$(id -u)" = 0 ] || S=sudo; $S apt-get update; $S apt-get install -y ffmpeg curl libegl1 libegl-mesa0 libgl1-mesa-dri libgl1 libxi6 libxkbcommon0 libsm6 libxrender1 libxfixes3 libxxf86vm1; fi
"${PYTHON:-python3.13}" -m venv venv; venv/bin/pip install -r requirements.txt
get(){ [ -f "$2" ] && echo "$3  $2" | sha256sum -c - >/dev/null 2>&1 || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
mkdir -p src/models; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
# The voice model is needed only for REMAKE=1; NOVOICE=1 skips it (354 MB)
if [ "${NOVOICE:-0}" != 1 ]; then
get $B/kokoro-v1.0.onnx src/models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $B/voices-v1.0.bin src/models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
