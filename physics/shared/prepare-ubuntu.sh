#!/bin/bash
# prepare-ubuntu.sh : run once, as root, on an empty Ubuntu 24.04 (x86-64) before a film's own setup.sh.
# It installs the base tools that the cloud machines which made the films already had:
# Python 3.13.18 as python3, Node.js 22.24.0 with npm, ffmpeg and the libraries that Blender, OpenGL and Chrome need.
# On your own computer, use a container or virtual machine: this puts another python3 first in the PATH.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends ca-certificates curl wget git sudo unzip zip xz-utils bzip2 zstd file bc jq time make gcc g++ libc6-dev pkg-config \
  ffmpeg flac sox libsndfile1 fontconfig libgomp1 libcairo2-dev libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libglx-mesa0 libgles2 libosmesa6 libgbm1 \
  libx11-6 libxcb1 libxext6 libxi6 libxrender1 libxfixes3 libxxf86vm1 libxkbcommon0 libsm6 libice6 libxrandr2 libxdamage1 libxcomposite1 \
  libnss3 libnspr4 libdbus-1-3 libatspi2.0-0t64 libatk1.0-0t64 libatk-bridge2.0-0t64 libcups2t64 libasound2t64 libpango-1.0-0 libglib2.0-0t64 python3-venv
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT; cd "$t"
get(){ curl -fsSL --retry 4 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.xz node.tar.xz d97f6cf3dcda8aac8401ffc168b0e6b6debb387a10816752e40e4bc88de33fa2
tar xJf node.tar.xz -C /usr/local --strip-components=1 --no-same-owner --wildcards '*/bin/*' '*/lib/*' '*/include/*' '*/share/*'
get https://github.com/astral-sh/uv/releases/download/0.14.0/uv-x86_64-unknown-linux-gnu.tar.gz uv.tar.gz 5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9
tar xzf uv.tar.gz --strip-components=1 --no-same-owner; install -m755 uv /usr/local/bin/uv
UV_PYTHON_INSTALL_DIR=/opt/python uv python install --no-bin 3.13.18
p=$(ls -d /opt/python/cpython-3.13.18-*/ | head -1); rm -f "$p"lib/python3.13/EXTERNALLY-MANAGED
for b in python3 python3.13 pip3; do ln -sf "$p"bin/$b /usr/local/bin/$b; done; ln -sf "$p"bin/python3 /usr/local/bin/python; ln -sf "$p"bin/pip3 /usr/local/bin/pip
hash -r; python3 --version; node --version; ffmpeg -version | head -1
