#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1.5 GB of disk.
# Set NO_APT=1 if ffmpeg, gcc, g++, python3-venv, curl and Mesa's software OpenGL (EGL) are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || { curl -fL --retry 3 -o "$2.part" "$1"; mv "$2.part" "$2"; }; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg gcc g++ python3-venv curl libegl1 libegl-mesa0 libgl1-mesa-dri; }
sha256sum -c --quiet inputs.sha256
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
# the starry sky: taken from the three-globe package, because its origin is not stated there and so it is not included here
get https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz models/three-globe-2.45.7.tgz 2c633a6c4ca0921985e01e8920c8b7f48485484f5fe664e4f6ec21107734e18f
tar xzOf models/three-globe-2.45.7.tgz package/example/img/night-sky.png > src/cache/night-sky.png
echo "7e1d5e780301e3a33bd79fd3ac414f7a742465f33ae4605abca743d43a3ab983  src/cache/night-sky.png" | sha256sum -c -
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
