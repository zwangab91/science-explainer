#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. No graphics card is needed.
# Set NO_APT=1 if ffmpeg, python3-venv, curl and the Mesa EGL libraries are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1). SPEECH=1 also fetches the optional speech checker.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl bzip2 libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libgles2; }
sha256sum -c --quiet inputs.sha256
${PYTHON:-python3} -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
if [ -n "${SPEECH:-}" ]; then
get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 models/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542
tar xjf models/whisper.tar.bz2 -C models; fi
echo "setup finished"
