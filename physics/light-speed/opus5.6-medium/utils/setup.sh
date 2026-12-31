#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 3 GB of disk.
# Set NO_APT=1 if ffmpeg, g++, curl and Blender's system libraries are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ curl libgl1 libegl1 libsm6 libice6 libx11-6 libxext6 libxi6 libxrender1 libxfixes3 libxxf86vm1 libxkbcommon0 libgomp1; }
sha256sum -c inputs.sha256
G=https://raw.githubusercontent.com
get $G/astronexus/HYG-Database/c7f7f883fe678cc7680169a50ccd7dcc49b060ce/hyg/CURRENT/hygdata_v41.csv dl/hyg.csv d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd
get $G/kbarbary/sfddata/7a5fe7fadf086561ba4748756e59a4c51d0ec632/SFD_dust_4096_ngp.fits dl/sfd/ngp.fits 50b6aaad0b880762d0fd081177802dcc17c39d7044a410dd5649e2dfd0503e97
get $G/kbarbary/sfddata/7a5fe7fadf086561ba4748756e59a4c51d0ec632/SFD_dust_4096_sgp.fits dl/sfd/sgp.fits 84891a59054adab44a7be54051e4dcf0e66e3f13eee0d845ce3739242f553b83
get $G/healpy/healpy/b98650e31f3ee854127a59f56b3ab4ffad85b899/test/data/wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits dl/wmap/wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits 6a048d351b78064e327a05b4fc73c4cfbab159ad8e39cfd21416bb4094ce2152
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx dl/kokoro.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin dl/voices.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
# Blender's Python module 5.3.1 needs Python 3.13, which Ubuntu 24.04 does not have. uv fetches a private copy.
if [ ! -x venv/bin/python ]; then
  if command -v python3.13 >/dev/null; then P=$(command -v python3.13); else
    command -v uv >/dev/null || { curl -fL --retry 3 -o dl/uv.tar.gz https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-unknown-linux-gnu.tar.gz; tar xzf dl/uv.tar.gz -C dl; export PATH=$PWD/dl/uv-x86_64-unknown-linux-gnu:$PATH; }
    uv python install 3.13; P=$(uv python find --no-project 3.13); fi
  "$P" -m venv venv
fi
venv/bin/python -m pip install -q -r requirements.txt
echo "setup finished"
