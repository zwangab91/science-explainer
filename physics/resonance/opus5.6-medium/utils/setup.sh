#!/bin/bash
# Installs the pinned tools into this folder. Ubuntu 24.04, x86_64, Python 3.13. NO_APT=1 skips system packages,
# NO_VOICE=1 skips the voice model (needed only for REMAKE=1), NO_PEOPLE=1 skips the child model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg curl git python3-venv libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1; }
sha256sum --quiet -c inputs.sha256
${PY:-python3.13} -m venv venv; venv/bin/pip install -q --extra-index-url https://download.blender.org/pypi/ -r requirements.txt
get(){ mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx ext/kok/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin ext/kok/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
if [ -z "${NO_PEOPLE:-}" ] && [ ! -d ext/rb/Assets ]; then
git clone --filter=blob:none --no-checkout https://github.com/microsoft/microsoft-rocketbox ext/rb
git -C ext/rb checkout 0943055db6ec570bcef9f2c8b41c9e5467c808f9 -- Assets/Avatars/Children/Female_Child_01 Assets/Animations/all_animations_max_motextr_static/f_sit_chair_idle_neutral_01.max.fbx; fi
echo "setup finished"
