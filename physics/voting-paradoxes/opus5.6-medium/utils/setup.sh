#!/bin/bash
# Ubuntu 24.04, x86-64. Set NO_APT=1 or NO_VOICE=1 to skip those parts.
set -e; cd "$(dirname "$0")"
[ -n "$NO_APT" ] || { sudo apt-get update; sudo apt-get install -y g++ libembree-dev libtbb-dev libegl1 libgl1 ffmpeg python3-venv curl; }
[ -d venv ] || python3 -m venv venv; . venv/bin/activate; pip install -q -r requirements.txt
get(){ [ -f "$2" ] || curl -fL -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
mkdir -p inputs/oidn voice work audio
get https://github.com/RenderKit/oidn/releases/download/v2.3.3/oidn-2.3.3.x86_64.linux.tar.gz inputs/oidn.tar.gz 3c385230d9e6f63527ba72f2229594dbac5051674219d72e0044b5d0b841796f
[ -d inputs/oidn/lib ] || tar xzf inputs/oidn.tar.gz -C inputs/oidn --strip-components=1
[ -n "$NO_VOICE" ] || { pip install -q kokoro-onnx==0.7.0; U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
 get $U/kokoro-v1.0.onnx voice/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5; get $U/voices-v1.0.bin voice/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; }
