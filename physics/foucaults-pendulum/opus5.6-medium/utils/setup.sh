#!/bin/bash
# Installs everything the build needs into this folder. Needs Linux x86_64, Python 3.13, Node 22, git, ffmpeg, curl, unzip.
# "bash setup.sh all" also fetches what is only needed to make the voice and the visitors again (REMAKE=1).
set -e; cd "$(dirname "$0")"
get(){ [ -f "$2" ] && echo "$3  $2" | sha256sum -c --quiet 2>/dev/null && return; mkdir -p "$(dirname "$2")"; curl -fL --retry 3 "$1" -o "$2"; echo "$3  $2" | sha256sum -c; }
[ -d venv ] || python3 -m venv venv; venv/bin/python -m pip install -q -r src/requirements.txt
(cd src/web && npm ci --silent)
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip dl/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -d dl/chrome-headless-shell-linux64 ] || unzip -q dl/chrome.zip -d dl
if [ "$1" = all ]; then
 K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
 get $K/kokoro-v1.0.onnx src/m/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
 get $K/voices-v1.0.bin src/m/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
 get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 dl/whisper.tar.bz2 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542
 [ -d src/m/sherpa-onnx-whisper-base.en ] || tar xjf dl/whisper.tar.bz2 -C src/m
 # the visitors: only the folders used, from one fixed commit
 if [ ! -d dl/rb/r/Assets ]; then mkdir -p dl/rb; rm -rf dl/rb/r; git clone -q --filter=blob:none --no-checkout https://github.com/microsoft/Microsoft-Rocketbox.git dl/rb/r
  cd dl/rb/r; A=Assets/Avatars; git checkout -q 0943055db6ec570bcef9f2c8b41c9e5467c808f9 -- $A/Adults/Female_Adult_05 $A/Adults/Female_Adult_09 $A/Adults/Male_Adult_03 $A/Adults/Male_Adult_07 $A/Adults/Male_Adult_18 $A/Professions/Business_Female_02 $A/Children/Female_Child_01 \
   $(for q in f_idle_neutral_01 f_idle_neutral_03 f_idle_neutral_05 m_idle_neutral_01 m_idle_neutral_02 m_idle_neutral_03; do echo Assets/Animations/all_animations_max_motextr_static/$q.max.fbx; done); fi
fi
echo ready
