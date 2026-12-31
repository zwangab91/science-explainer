#!/bin/bash
# Installs what the film needs, inside this folder. Ubuntu 24.04, x86_64, Python 3.13 (set PY to its path).
# NO_APT=1 skips system packages. NO_VOICE=1 skips the voice model (only needed to record the narration again).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y curl ffmpeg g++ libegl1 libgl1-mesa-dri libgles2 libglib2.0-0 libxi6 libxxf86vm1 libxfixes3 libxrender1 libxkbcommon0 libsm6; }
${PY:-python3.13} -m venv venv; venv/bin/pip install -q -r requirements.txt
sha256sum -c --quiet inputs.sha256
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/pip install -q -r requirements-voice.txt; mkdir -p models; R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f models/$f ] || curl -fL --retry 3 -o models/$f $R/$f; done
  sha256sum -c models.sha256
fi
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC ring.cpp -o ring.so
echo "setup finished"
