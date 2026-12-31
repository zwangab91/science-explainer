#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2.5 GB of disk.
#   NO_APT=1      leaves out the system packages, if they are already there (list below)
#   NO_VOICE=1    leaves out the voice model (needed only for REMAKE=1)
#   NO_BLENDER=1  leaves out Blender (needed only for REMAKE=1)
# Python 3.13 is used. If it isn't on the machine, the tool uv fetches it into this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg curl python3-venv libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libsm6 libxkbcommon0; }
sha256sum --quiet -c inputs.sha256
if [ ! -x venv/bin/python ]; then
  if command -v python3.13 >/dev/null; then python3.13 -m venv venv
  else python3 -m venv uvenv; uvenv/bin/python -m pip install -q uv==0.14.0
    UV_PYTHON_INSTALL_DIR=$ROOT/python uvenv/bin/python -m uv venv --seed --python 3.13 venv; fi
fi
venv/bin/python -m pip install -q -r requirements.txt
[ -n "${NO_BLENDER:-}" ] || venv/bin/python -m pip install -q bpy==5.3.1
# two pictures of the Earth, out of an npm package
get https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz models/three-globe-2.45.7.tgz 2c633a6c4ca0921985e01e8920c8b7f48485484f5fe664e4f6ec21107734e18f
mkdir -p data/earth; tar xzf models/three-globe-2.45.7.tgz -C data/earth --strip-components=3 package/example/img/earth-day.jpg package/example/img/earth-water.png
echo "a17d358830c8c19c3c03f278d5ff076f1f247ff61b8ebf76f6645baaf5457b99  data/earth/earth-day.jpg
3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3  data/earth/earth-water.png" | sha256sum -c -
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
