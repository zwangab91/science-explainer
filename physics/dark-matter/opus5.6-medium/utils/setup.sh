#!/bin/bash
# Installs the system packages and the pinned Python packages on Ubuntu 24.04 (as root), for Python 3.13. Put simulation-data.tar.gz in this folder first to skip 40 minutes of simulation.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"
apt-get update -qq; apt-get install -y -qq g++ ffmpeg libegl1 libgl1-mesa-dri espeak-ng libxi6 libxxf86vm1 libxfixes3 libxrender1 libsm6 libxkbcommon0
python3 -m pip install numpy==2.5.3 scipy==1.18.1 moderngl==5.13.0 glcontext==3.3.0 pillow==13.0.0 soundfile==0.14.0 kokoro-onnx==0.7.0 bpy==5.3.1
mkdir -p cache audio plates seg pv
g++ -O3 -march=native -ffast-math -shared -fPIC splat.cpp -o splat.so
g++ -O3 -march=native -ffast-math -fopenmp gal.cpp -o gal
g++ -O3 -march=native -ffast-math -fopenmp clus.cpp -o clus
if [ -f simulation-data.tar.gz ]; then tar xzf simulation-data.tar.gz; fi
