#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 6 GB of disk for a full build.
# NO_APT=1: ffmpeg, node 22, python 3.13 with venv and curl are already there. NO_VOICE=1: skip the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg curl libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6; }
N=https://raw.githubusercontent.com/nasa/NASA-3D-Resources/11ebb4ee043715aefbba6aeec8a61746fad67fa7
get "$N/3D%20Models/Z2%20Spacesuit/Z2%20Spacesuit.glb" glb/raw/Z2_Spacesuit.glb 4199762c27f8e730030a7bf9f1a453c203457e84c33b36247c0237a74f9a0c2a
get "$N/3D%20Models/Apollo%20Lunar%20Module/Apollo%20Lunar%20Module.glb" glb/raw/Apollo_Lunar_Module.glb 379101dfcee399267addf771709107c35e826b0b9e5233272f123e4c8a585c4e
npm ci
for m in Z2_Spacesuit Apollo_Lunar_Module; do [ -f glb/$m.glb ] || npx gltf-transform copy glb/raw/$m.glb glb/$m.glb; done   # unpacks Draco compression
sha256sum -c inputs.sha256
${PYTHON:-python3.13} -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
