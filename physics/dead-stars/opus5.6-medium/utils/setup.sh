#!/bin/bash
# Installs the system packages and the pinned Python packages on Ubuntu 24.04 (as root), for Python 3.13.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"
apt-get update -qq; apt-get install -y -qq ffmpeg libegl1 libgl1-mesa-dri
python3 -m pip install -r requirements.txt
mkdir -p seg out
