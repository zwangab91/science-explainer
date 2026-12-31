#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1.5 GB of disk (3 GB with BLENDER=1).
#   NO_APT=1    skip the system packages (ffmpeg, python3-venv, curl, libegl1, libgl1, libgl1-mesa-dri are already there)
#   NO_VOICE=1  leave out the voice model and the nuclear rate library (both needed only for REMAKE=1)
#   BLENDER=1   also install Blender's Python module (needed only to draw the three glass pictures again)
#   PYTHON=/path/to/python3.13   use this Python
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl libegl1 libgl1 libgl1-mesa-dri libxrender1 libxi6 libxkbcommon0 libsm6 libice6 libxxf86vm1 libxfixes3; }
sha256sum -c inputs.sha256
if [ ! -x venv/bin/python ]; then
  PY=${PYTHON:-python3}
  if [ "$("$PY" -c 'import sys;print("%d.%d"%sys.version_info[:2])')" != 3.13 ]; then   # the film was made with 3.13.18; 3.13.14 is what this uv can fetch
    python3 -m venv tools; tools/bin/python -m pip install -q uv==0.11.32
    tools/bin/uv venv --python 3.13.14 --python-preference only-managed --seed venv
  else "$PY" -m venv venv; fi
fi
venv/bin/python -m pip install -q -r requirements.txt -c constraints.txt
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/python -m pip install -q -r requirements-remake.txt -c constraints.txt
  R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
[ -z "${BLENDER:-}" ] || venv/bin/python -m pip install -q bpy==5.3.1 -c constraints.txt
echo "setup finished"
