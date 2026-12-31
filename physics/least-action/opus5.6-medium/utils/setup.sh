#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2.5 GB of disk.
# NO_APT=1      ffmpeg, python3-venv, curl and the system libraries below are already there
# NO_VOICE=1    leave out the voice model (needed only to record the narration again)
# NO_BLENDER=1  leave out Blender (needed only to draw the three painted backgrounds again)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl libegl1 libgl1 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 libice6; }
sha256sum -c inputs.sha256
# The film was made with Python 3.13, which Ubuntu 24.04 does not carry. uv, a small installer, fetches it.
W=uv-0.14.0-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
get https://files.pythonhosted.org/packages/82/2e/71128f4d8235d7d82560f0c9ab305f26880a2122e4402f464dff7aae14f1/$W models/$W db600d1278ae358b79cad74f956e1e147a9d234303dbf67c2749bb9f0446bb66
[ -x tools/bin/python ] || python3 -m venv tools
tools/bin/pip install -q "models/$W"
export UV_PYTHON_PREFERENCE=only-managed UV_PYTHON_INSTALL_DIR="$PWD/python" UV_CACHE_DIR="$PWD/models/uv-cache"
[ -x venv/bin/python ] || tools/bin/python -m uv venv --python "${PYTHON:-3.13.18}" venv
tools/bin/python -m uv pip install --python venv/bin/python -r requirements.txt
if [ -z "${NO_BLENDER:-}" ]; then
  B=bpy-5.3.1-cp313-cp313-manylinux_2_28_x86_64.whl
  get https://files.pythonhosted.org/packages/7a/ab/b8de75a117ccd13cb5affb61276cbd9bb80bc7009bec7d30ea810f2bc34e/$B models/$B 840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177
  tools/bin/python -m uv pip install --python venv/bin/python "models/$B"
fi
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
