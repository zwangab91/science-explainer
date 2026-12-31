#!/bin/bash
# Installs everything the film needs. Made for Ubuntu 24.04 on x86_64. Usage: bash setup.sh
# With VOICE=1 it also fetches the Kokoro voice model (354 MB), needed only to make the narration again.
# With CHECK=1 it also fetches the Whisper model (209 MB), needed only for the optional transcript check.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
SUDO=$([ "$(id -u)" = 0 ] || echo sudo)
if [ -z "${SKIP_APT:-}" ]; then
  $SUDO apt-get update
  $SUDO apt-get install -y gcc libc6-dev ffmpeg libegl1 libgl1 libsndfile1 curl ca-certificates bzip2
fi
if ! command -v uv >/dev/null; then # uv installs Python 3.13 and the packages; this is the version the film was tested with
  mkdir -p downloads; U=downloads/uv.tar.gz
  curl -fL --retry 3 -o $U https://github.com/astral-sh/uv/releases/download/0.11.32/uv-x86_64-unknown-linux-gnu.tar.gz
  echo "aab924fd522efd06f1c5f3b93a243864fc453132c94b2dc49f1371b528a4b967  $U" | sha256sum -c -
  tar xzf $U -C downloads; export PATH="$PWD/downloads/uv-x86_64-unknown-linux-gnu:$PATH"
fi
[ -d venv ] || uv venv --python 3.13 venv
uv pip install --python venv/bin/python -r requirements.txt
sha256sum -c inputs/SHA256SUMS
get(){ # address, file, sha256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
if [ -n "${VOICE:-}" ]; then
  uv pip install --python venv/bin/python -r requirements-voice.txt
  B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $B/kokoro-v1.0.onnx downloads/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $B/voices-v1.0.bin downloads/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
if [ -n "${CHECK:-}" ]; then
  uv pip install --python venv/bin/python -r requirements-voice.txt
  T=downloads/whisper; mkdir -p $T
  [ -d $T/sherpa-onnx-whisper-base.en ] || curl -fL --retry 3 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C $T
  (cd $T/sherpa-onnx-whisper-base.en && sha256sum -c) <<S
ef6b936f4c9b1d90a3b68634b60c4ed8576b26172b33c2535ec0e933c9edb823  base.en-encoder.int8.onnx
f7162ad6db2dbef16cfaeaa7f945b9d7dd9c1b8d472f6aca82f2273d185e4d41  base.en-decoder.int8.onnx
306cd27f03c1a714eca7108e03d66b7dc042abe8c258b44c199a7ed9838dd930  base.en-tokens.txt
S
fi
echo "setup finished"
