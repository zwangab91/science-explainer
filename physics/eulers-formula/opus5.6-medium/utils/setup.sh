#!/bin/bash
# Installs everything the build needs into this folder. Needs Linux x86_64, Python 3.13, Node 22, git, ffmpeg, curl, unzip.
# "bash setup.sh all" also fetches what is only needed to make the voice and the walker again (REMAKE=1).
set -e; cd "$(dirname "$0")"
get(){ [ -f "$2" ] && echo "$3  $2" | sha256sum -c --quiet 2>/dev/null && return; mkdir -p "$(dirname "$2")"; curl -fL --retry 3 "$1" -o "$2"; echo "$3  $2" | sha256sum -c; }
[ -d venv ] || python3 -m venv venv; venv/bin/python -m pip install -q -r src/requirements.txt
if ! node -v 2>/dev/null | grep -q '^v22'; then get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz dl/node.tgz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463; [ -d dl/node ] || { mkdir -p dl/node; tar xzf dl/node.tgz -C dl/node --strip-components=1; }; export PATH="$PWD/dl/node/bin:$PATH"; fi
(cd src/web && npm ci --silent)
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip dl/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -d dl/chrome-headless-shell-linux64 ] || unzip -q dl/chrome.zip -d dl
if [ "$1" = all ]; then
 K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
 get $K/kokoro-v1.0.onnx src/m/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
 get $K/voices-v1.0.bin src/m/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
 get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 dl/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542
 [ -d src/m/sherpa-onnx-whisper-base.en ] || tar xjf dl/whisper.tar.bz2 -C src/m
 # the walker and his four recorded movements: only the files used, from one fixed commit
 if [ ! -d dl/rb/r/Assets ]; then mkdir -p dl/rb; rm -rf dl/rb/r; git clone -q --filter=blob:none --no-checkout https://github.com/microsoft/Microsoft-Rocketbox.git dl/rb/r
  cd dl/rb/r; A=Assets/Animations/all_animations_max_motextr; git checkout -q 0943055db6ec570bcef9f2c8b41c9e5467c808f9 -- Assets/Avatars/Adults/Male_Adult_18 ${A}_static/m_idle_neutral_01.max.fbx ${A}_xy/m_walk_neutral_01.max.fbx ${A}_xy/m_run_slow_01.max.fbx ${A}_xy/m_run_neutral_01.max.fbx; fi
fi
echo ready
