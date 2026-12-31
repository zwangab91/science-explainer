#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 3 GB of disk.
# NO_APT=1    ffmpeg, xz, curl, a C compiler, the cairo headers and Mesa's software OpenGL are already installed
# NO_VOICE=1  leaves out the voice model (needed only for REMAKE=1 or STEP=voice)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; } # address, file, SHA-256
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg xz-utils curl python3-venv gcc pkg-config libcairo2-dev libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libxrender1 libxi6 libxkbcommon0 libsm6 libice6 libxxf86vm1 libxfixes3; }
sha256sum -c inputs.sha256
# Blender's Python package exists only for Python 3.13, so a private copy of 3.13.18 is fetched with uv
[ -x uv/bin/uv ] || { python3 -m venv uv; uv/bin/pip install -q uv==0.14.0; }
[ -x venv/bin/python ] || UV_PYTHON_INSTALL_DIR=$PWD/python uv/bin/uv venv -q --python-preference only-managed --python 3.13.18 venv
uv/bin/uv pip install -q --python venv/bin/python -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx src/tts/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin src/tts/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
