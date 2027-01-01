#!/bin/bash
# Draws frames and compares them with a finished film: bash test.sh /path/to/film.mp4     (FRAMES="100 200" picks others)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"
"${PY:-$PWD/venv/bin/python}" checks/check-frames.py "$film" ${FRAMES:-240 660 1800 3000 4080 5400 6480}
