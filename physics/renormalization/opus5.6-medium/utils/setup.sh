#!/bin/bash
# Installs the system packages and the pinned Python packages on Ubuntu 24.04 (as root), for Python 3.13. The scripts expect this folder at /tmp/w, so a link is made there. Put the render-data.tar.gz.* files in this folder.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"
apt-get update -qq; apt-get install -y -qq ffmpeg g++ libegl1 libegl-mesa0 libgl1-mesa-dri
python3 -m pip install numpy==2.5.3 scipy==1.18.1 pillow==13.0.0 moderngl==5.13.0 glcontext==3.3.0 soundfile==0.14.0
[ "$PWD" = /tmp/w ] || [ -e /tmp/w ] || ln -s "$PWD" /tmp/w
