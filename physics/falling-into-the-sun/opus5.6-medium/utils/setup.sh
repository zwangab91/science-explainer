#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2 GB of disk (3 GB more for the build).
# NO_APT=1 if ffmpeg, python3-venv, curl and the Mesa software renderer (libegl1, libgl1-mesa-dri, libegl-mesa0) are already there.
# NO_VOICE=1 leaves out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl libegl1 libgl1 libegl-mesa0 libgl1-mesa-dri; }
sha256sum -c inputs.sha256
# the solar model as published (its numbers are already in src/model.npz; needed only for REMAKE=1)
get https://raw.githubusercontent.com/aws-samples/sample-stellar-jax/fa7b6edd0e75f052e76db9897860088048c8a2d2/src/stellar_jax/data/model_s/fgong.l5bi.d.15c models/fgong.l5bi.d.15c a30c31b9f6af2e5918f49d3808c0dade54f9946133b679b86949fc73625c2393
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
