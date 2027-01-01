#!/bin/bash
# Installs the system packages and the pinned Python packages on Ubuntu 24.04 (as root), for Python 3.13.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"
apt-get update -qq; apt-get install -y -qq ffmpeg libegl1 libegl-mesa0 libgl1-mesa-dri espeak-ng
python3 -m pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 soundfile==0.14.0 numba==0.68.1
mkdir -p seg audio
