#!/bin/bash
# Ubuntu 24.04. Installs pinned packages and downloads the voice model.
set -e; cd "$(dirname "$0")"
apt-get update && apt-get install -y g++ python3 python3-pip ffmpeg libegl1 libgl1-mesa-dri libegl-mesa0 curl
pip install -r requirements.txt
mkdir -p src/models; cd src/models
get(){ [ -f "$1" ] || curl -fL -o "$1" "$2"; echo "$3  $1" | sha256sum -c; }
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get kokoro-v1.0.onnx $B/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get voices-v1.0.bin $B/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
# only for the optional narration proofread (asr.py)
if [ "$WITH_ASR" = 1 ]; then get w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542; tar xjf w.tar.bz2; fi
