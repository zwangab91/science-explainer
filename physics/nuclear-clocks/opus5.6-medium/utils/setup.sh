#!/bin/bash
# Installs the tools and compiles the path tracer. Ubuntu 24.04, run as root (or with sudo).
# WITH_VOICE=1 ./setup.sh also downloads the voice model (354 MB), needed only to record the narration again.
set -e
cd "$(dirname "$0")"
apt-get update -qq && apt-get install -y -qq ffmpeg g++ libegl1 libgl1-mesa-dri flac curl
pip install -r requirements.txt
(cd src && mkdir -p cache audio seg out && g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC pt.cpp -o pt.so)
if [ "$WITH_VOICE" = 1 ]; then
  mkdir -p models; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f models/$f ] || curl -fL -o models/$f $B/$f; done
  (cd models && sha256sum -c ../models.sha256)
fi
