#!/bin/bash
# Installs the pinned tools and fetches the inputs into this folder. Written for Ubuntu 24.04, x86_64. Needs about 3 GB of disk.
# NO_APT=1      ffmpeg, curl, python3-venv and the Mesa and Blender system libraries are already there
# NO_VOICE=1    leave out the voice model (needed only to record the narration again)
# NO_BLENDER=1  leave out Blender (needed only to make the still pictures again)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg curl python3-venv libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libxrender1 libxi6 libxkbcommon0 libsm6 libice6 libxxf86vm1 libxfixes3; }
sha256sum --quiet -c inputs.sha256
# Python 3.13 (Ubuntu 24.04 has 3.12, but Blender's module needs 3.13), kept inside this folder
[ -x uv/bin/uv ] || { python3 -m venv uv; uv/bin/pip install -q uv==0.14.0; }
[ -x venv/bin/python ] || UV_PYTHON_INSTALL_DIR=$PWD/python uv/bin/uv venv -q --python-preference only-managed --python 3.13.18 venv
if [ -n "${NO_BLENDER:-}" ]; then grep -v "^bpy==" requirements.txt > .req.txt; else cp requirements.txt .req.txt; fi
uv/bin/uv pip install -q --python venv/bin/python -r .req.txt
K=https://raw.githubusercontent.com/ajwheeler/Korg.jl/1b6ba0c196e6e7ff97f34fbb4810f98b31157031
while read -r sum f; do get "$K/$f" "src/inputs/korg/$f" "$sum"; done < korg.sha256
get https://registry.npmjs.org/d3-celestial/-/d3-celestial-0.7.35.tgz src/inputs/d3-celestial-0.7.35.tgz 490796718c201e15f38c324bda5458fc4de22519313093bf261b628185eaae81
tar xzf src/inputs/d3-celestial-0.7.35.tgz -C src/inputs --strip-components=2 package/data/stars.8.json
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
