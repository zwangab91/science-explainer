#!/bin/bash
# Installs the pinned packages, downloads the voice model, and puts every input where the scripts look for it.
# NO_APT=1 skips the system packages, NO_PIP=1 the Python packages, NO_VOICE=1 the 350 MB voice model
# (needed only to record the narration again). Python 3.13 on 64-bit Linux.
set -e;cd "$(dirname "$0")"
[ -n "$NO_APT" ] || apt-get install -y ffmpeg libegl1 libgl1 libxi6 libxxf86vm1 libxfixes3 libxrender1 libsm6 libxkbcommon0
[ -n "$NO_PIP" ] || pip install -r requirements.txt
sha256sum -c --quiet inputs.sha256
mkdir -p a pl bl/t bl/log vo deliver seg rb/r/Assets arch/cmb-afterglow/web0/tex
gunzip -c inputs/hygdata_v41.csv.gz > a/hyg_hygdata_v41.csv
cp -r inputs/rocketbox/Assets/. rb/r/Assets/;cp inputs/earth-blue-marble.jpg arch/cmb-afterglow/web0/tex/
cp plates/*.npy pl/;cp plates/*.exr bl/t/
ffmpeg -y -v error -i audio/narration.flac vo/vo.wav;cp audio/mix.flac vo/
if [ -z "$NO_VOICE" ];then cd vo;B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin;do [ -f $f ]||curl -fL -o $f $B/$f;done
echo "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5  kokoro-v1.0.onnx
bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  voices-v1.0.bin"|sha256sum -c;fi
echo SETUP DONE
