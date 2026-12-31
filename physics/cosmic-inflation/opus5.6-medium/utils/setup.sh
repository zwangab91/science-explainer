#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64, Python 3.13. Needs about 3 GB of disk.
# NO_APT=1: skip the system packages. NO_VOICE=1: skip the voice model (only needed with REMAKE_VOICE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; } # address, file, SHA-256
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y curl ffmpeg libegl1 libgl1-mesa-dri libsm6 libxi6 libxkbcommon0 libxxf86vm1 libxfixes3 libxrender1; }
sha256sum -c --quiet inputs.sha256
P=${PYTHON:-python3.13}; $P -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
