#!/bin/bash
# Installs everything the film needs. Tested on Ubuntu 24.04, x86-64, Python 3.13.
set -e; cd "$(dirname "$0")"
S=; [ "$(id -u)" = 0 ] || S=sudo
$S apt-get update; $S apt-get install -y ffmpeg g++ libegl1 libgl1-mesa-dri curl bzip2
PY=${PYTHON:-python3.13}; [ -d venv ] || $PY -m venv venv
venv/bin/pip install -r requirements.txt
mkdir -p src/models; cd src/models
get(){ [ -f "$2" ] || curl -fL -o "$2" "$1"; echo "$3  $2" | sha256sum -c; }
K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $K/kokoro-v1.0.onnx kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $K/voices-v1.0.bin voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
# speech recogniser: only for the optional check in src/asr.py
if [ "$ASR" = 1 ]; then
  D=sherpa-onnx-whisper-base.en
  [ -d $D ] || { curl -fL -O https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$D.tar.bz2; tar xjf $D.tar.bz2; }
  echo "ef6b936f4c9b1d90a3b68634b60c4ed8576b26172b33c2535ec0e933c9edb823  $D/base.en-encoder.int8.onnx
f7162ad6db2dbef16cfaeaa7f945b9d7dd9c1b8d472f6aca82f2273d185e4d41  $D/base.en-decoder.int8.onnx
306cd27f03c1a714eca7108e03d66b7dc042abe8c258b44c199a7ed9838dd930  $D/base.en-tokens.txt" | sha256sum -c
fi
echo ready
