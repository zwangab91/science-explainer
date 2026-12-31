#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2 GB of disk (the build needs 6 GB more).
# Set NO_APT=1 if ffmpeg, python3-venv, curl and bzip2 are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1). Set PYTHON=python3.13 to choose the Python.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl bzip2; }
sha256sum -c inputs.sha256
[ -x venv/bin/python ] || "${PYTHON:-python3}" -m venv venv
venv/bin/python -m pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/python -m pip install -q -r requirements-voice.txt
  R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get "$R/kokoro-v1.0.onnx" models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get "$R/voices-v1.0.bin" models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
venv/bin/python src/fonts.py
echo "setup finished"
