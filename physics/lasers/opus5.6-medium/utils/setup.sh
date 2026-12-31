#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 3 GB of disk.
# NO_APT=1      leave out apt: ffmpeg, python3-venv, curl, unzip and the browser's system libraries are already there
# NO_VOICE=1    leave out the voice model and the sound tools (needed only for REMAKE=1)
# NO_BLENDER=1  leave out Blender (needed only for STILLS=1)
# WITH_ASR=1    also fetch the speech recogniser used to proof-read the narration (checks/asr.py)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip xz-utils bzip2; }
sha256sum -c --quiet inputs.sha256
export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
case "$(node -v 2>/dev/null || true)" in v22.*) ;; *)
  get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz models/node22.tar.gz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463
  tar xzf models/node22.tar.gz;; esac
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip
(cd src/web && npm ci)
[ -n "${NO_APT:-}" ] || (cd src/web && $S env "PATH=$PATH" npx playwright-core install-deps chromium)
if [ -z "${NO_VOICE:-}" ] || [ -z "${NO_BLENDER:-}" ]; then
  # Python 3.13.18, the version the film was made with (Blender 5.3 needs 3.13), kept inside this folder
  [ -x tools/bin/uv ] || { python3 -m venv tools; tools/bin/pip install -q uv==0.14.0; }
  export UV_PYTHON_INSTALL_DIR="$ROOT/tools/python"
  [ -x venv/bin/python ] || tools/bin/uv venv -q --python 3.13.18 --managed-python venv
fi
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  tools/bin/uv pip install -q --python venv/bin/python -r requirements.txt
  get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
[ -n "${NO_BLENDER:-}" ] || tools/bin/uv pip install -q --python venv/bin/python -r requirements-blender.txt
if [ -n "${WITH_ASR:-}" ]; then
  get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 models/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542
  [ -d models/sherpa-onnx-whisper-base.en ] || tar xjf models/whisper.tar.bz2 -C models; fi
echo "setup finished"
