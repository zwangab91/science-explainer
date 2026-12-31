#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1 GB of disk (2.5 GB with BLENDER=1).
#   NO_APT=1    ffmpeg, python3-venv, curl and the software 3D driver (Mesa llvmpipe with EGL) are already there
#   NO_VOICE=1  leave out the voice model (needed only for REMAKE=sound)
#   BLENDER=1   also install Blender as a Python package (needed only for REMAKE=van)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fsSL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
if [ -z "${NO_APT:-}" ]; then $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl ca-certificates libegl1 libegl-mesa0 libgl1-mesa-dri libgl1 libgomp1
  [ -z "${BLENDER:-}" ] || $S apt-get install -y libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6; fi
sha256sum -c inputs.sha256
# The film was made with Python 3.13, which Ubuntu 24.04 does not carry: uv fetches exactly that version into this folder.
export UV_PYTHON_INSTALL_DIR=$ROOT/python UV_CACHE_DIR=$ROOT/.uv-cache UV_LINK_MODE=copy
[ -d uvenv ] || python3 -m venv uvenv; uvenv/bin/python -m pip install -q uv==0.14.0
[ -d venv ] || uvenv/bin/python -m uv venv -q --managed-python --python 3.13.18 venv
add(){ uvenv/bin/python -m uv pip install -q --python venv/bin/python -r requirements.txt "$@"; }
add
if [ -z "${NO_VOICE:-}" ]; then add -r requirements-voice.txt; R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
[ -z "${BLENDER:-}" ] || add -r requirements-blender.txt
echo "setup finished"
