#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs Python 3.13 and about 1 GB of disk (3 GB with REMAKE tools).
# Set NO_APT=1 if ffmpeg, curl and Python 3.13 with venv are already there.
# Set NO_VOICE=1 to leave out what only REMAKE=1 needs: the voice model and Blender.
# Set PYTHON=/path/to/python3.13 if it is not called python3.13.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg curl; }
PYTHON=${PYTHON:-python3.13}
command -v "$PYTHON" >/dev/null || { echo "Python 3.13 not found. Ubuntu 24.04 does not carry it: install it (for example with 'uv python install 3.13') and set PYTHON."; exit 1; }
sha256sum --quiet -c inputs.sha256
"$PYTHON" -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/pip install -q -r requirements-remake.txt
  R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
echo "setup finished"
