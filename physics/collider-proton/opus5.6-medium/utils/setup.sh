#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 1 GB of disk. No graphics card needed.
# NO_APT=1     if ffmpeg, python3-venv, curl and the Mesa libraries (libegl1 libgl1 libgl1-mesa-dri) are already there.
# NO_VOICE=1   leaves out the voice model (needed only for REMAKE=1).
# TILES=1      also downloads the 182 height-map tiles (needed only for REMAKE=1; 21 MB).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl libegl1 libgl1 libgl1-mesa-dri; }
sha256sum -c inputs.sha256
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
if [ -n "${TILES:-}" ]; then
  mkdir -p data/tiles
  while read -r h f; do [ -f "data/tiles/$f" ] || { n=${f%.png}; echo "url = https://s3.amazonaws.com/elevation-tiles-prod/terrarium/12/${n%_*}/${n#*_}.png"; echo "output = data/tiles/$f"; }; done < data/terrain-tiles.sha256 > data/tiles.curl
  [ ! -s data/tiles.curl ] || curl -fsS --retry 3 -Z --parallel-max 8 -K data/tiles.curl
  (cd data/tiles && sha256sum --quiet -c ../terrain-tiles.sha256 && echo "tiles OK")
fi
echo "setup finished"
