#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4   (run setup.sh first)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"
[ -f out/voice/k3.wav ] && [ -f assets/cmb.npy ] && [ -f src/liblake.so ] || STOP=prepare bash build.sh
venv/bin/python src/compare.py "$film" ${TIMES:-6 27 45 84 117 180 212 262}
