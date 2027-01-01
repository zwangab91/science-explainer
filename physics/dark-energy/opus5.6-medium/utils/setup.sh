#!/bin/bash
# Installs the system packages and the pinned Python packages on Ubuntu 24.04 (as root), for Python 3.13. The scripts expect this folder at /root/f, so a link is made there.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"
apt-get update -qq; apt-get install -y -qq ffmpeg libegl1 libgl1-mesa-dri libxi6 libxxf86vm1 libxfixes3 libxrender1 libsm6 libxkbcommon0
python3 -m pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 kokoro-onnx==0.7.0 onnxruntime==1.29.0 soundfile==0.14.0 sherpa-onnx==2.0.4 bpy==5.3.1
[ "$PWD" = /root/f ] || [ -e /root/f ] || ln -s "$PWD" /root/f
mkdir -p seg cache out st audio
