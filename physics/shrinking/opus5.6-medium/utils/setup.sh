#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64.
#   NO_APT=1     leaves out the system packages (ffmpeg, curl, and Mesa, which draws OpenGL pictures without a graphics card)
#   NO_VOICE=1   leaves out the voice model (needed only for REMAKE=1)
#   BLENDER=1    also installs Blender as a Python package, about 430 MB (needed for REMAKE=1; installed by itself if a skin plate is missing)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || { curl -fL --retry 3 -o "$2.part" "$1"; mv "$2.part" "$2"; }; echo "$3  $2" | sha256sum -c -; }
if [ -z "${NO_APT:-}" ]; then $S apt-get update; $S apt-get install -y ffmpeg curl ca-certificates libegl1 libgl1 libgl1-mesa-dri libegl-mesa0; fi
sha256sum -c inputs.sha256; sha256sum -c --ignore-missing plates-close-up.sha256 || [ ! -f plates/plate08.mkv ]
n=$(ls plates/plate*.mkv 2>/dev/null | wc -l)
if [ "$n" -lt 14 ]; then echo "$n of 14 skin plates are here: Blender will make the others"; BLENDER=1; fi
# Python 3.13 (Blender's package needs exactly this version, and Ubuntu 24.04 has 3.12)
get https://github.com/astral-sh/uv/releases/download/0.11.32/uv-x86_64-unknown-linux-gnu.tar.gz models/uv.tar.gz aab924fd522efd06f1c5f3b93a243864fc453132c94b2dc49f1371b528a4b967
tar xzf models/uv.tar.gz -C models; UV=$ROOT/models/uv-x86_64-unknown-linux-gnu/uv
export UV_PYTHON_INSTALL_DIR=$ROOT/models/python UV_PYTHON_PREFERENCE=only-managed UV_CACHE_DIR=$ROOT/models/uv-cache
[ -x venv/bin/python ] || "$UV" venv --python 3.13.14 venv
r=(-r requirements.txt); [ -n "${NO_VOICE:-}" ] || r+=(-r requirements-voice.txt)
if [ -n "${BLENDER:-}" ]; then r+=(-r requirements-blender.txt); [ -n "${NO_APT:-}" ] || $S apt-get install -y libxrender1 libxi6 libxkbcommon0 libsm6 libxxf86vm1 libxfixes3 libice6; fi
"$UV" pip install --python venv/bin/python "${r[@]}"
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
