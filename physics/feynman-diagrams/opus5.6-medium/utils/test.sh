#!/bin/bash
# Draws eight frames and compares them with a finished film: bash test.sh /path/to/film.mp4      (after setup.sh and STEP=prepare build.sh)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; cd src/app
LP_NUM_THREADS=4 "$ROOT/venv/bin/python" check_frames.py "$film" ${FRAMES:-200 860 1320 2600 4000 5250 5800 7300}
