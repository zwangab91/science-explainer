#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64, python 3.12 or newer. Needs about 1 GB of disk.
# NO_APT=1    if ffmpeg, gcc, g++, python3-venv, curl and the two system libraries below are already there
# NO_VOICE=1  leaves out the voice model (needed only for REMAKE=1)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg gcc g++ python3-venv curl libegl1 libgl1; }
sha256sum -c --quiet inputs.sha256
get https://raw.githubusercontent.com/astronexus/HYG-Database/3bf37f4b2d5460e1278286320d1d62fab9b493c1/hyg/CURRENT/hygdata_v41.csv inputs/hygdata_v41.csv d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/pip install -q -r requirements-voice.txt; R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
echo "setup finished"
