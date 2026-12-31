#!/bin/bash
# Installs what the film needs on a clean Ubuntu 24.04 machine and fetches the voice models. Run once, as root.
set -e
cd "$(dirname "$0")"
apt-get update && apt-get install -y ffmpeg python3-pip libegl1 libgl1-mesa-dri libglx-mesa0 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6 bzip2 curl
ls /usr/lib/x86_64-linux-gnu/libEGL.so >/dev/null 2>&1 || ln -s libEGL.so.1 /usr/lib/x86_64-linux-gnu/libEGL.so
# Python 3.13 is needed (bpy 5.3.1 has no build for other versions)
python3 -m pip install -r requirements.txt
mkdir -p models; cd models
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kokoro-v1.0.onnx ] || curl -fL -o kokoro-v1.0.onnx $K/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -fL -o voices-v1.0.bin $K/voices-v1.0.bin
echo "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5  kokoro-v1.0.onnx
bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  voices-v1.0.bin" | sha256sum -c
# only for proofreading the narration (asr.py), not needed for the film
if [ "$ASR" = 1 ]; then curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj; fi
