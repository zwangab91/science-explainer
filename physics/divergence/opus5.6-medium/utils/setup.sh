#!/bin/bash
# Installs what the film needs on a clean Ubuntu 24.04 machine and fetches the voice model. Run once, as root.
# NO_APT=1 skips system packages, NO_VOICE=1 skips the voice model (the recorded narration is included), ASR=1 also fetches the proofreading model.
set -e
cd "$(dirname "$0")"
if [ "$NO_APT" != 1 ]; then
  apt-get update; apt-get install -y ffmpeg python3-pip libegl1 libegl-mesa0 libgl1-mesa-dri libglx-mesa0 libgl1 bzip2 curl
  ls /usr/lib/x86_64-linux-gnu/libEGL.so >/dev/null 2>&1 || ln -s libEGL.so.1 /usr/lib/x86_64-linux-gnu/libEGL.so
fi
python3 -m pip install -r requirements.txt
mkdir -p models; cd models
if [ "$NO_VOICE" != 1 ]; then
  K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  [ -f kokoro-v1.0.onnx ] || curl -fL -o kokoro-v1.0.onnx $K/kokoro-v1.0.onnx
  [ -f voices-v1.0.bin ] || curl -fL -o voices-v1.0.bin $K/voices-v1.0.bin
  echo "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5  kokoro-v1.0.onnx
bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  voices-v1.0.bin" | sha256sum -c
fi
if [ "$ASR" = 1 ]; then curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj; fi
