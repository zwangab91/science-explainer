#!/bin/bash
# Draws six frames and compares them with a finished film: bash test.sh /path/to/film.mp4   (other frames: FRAMES="100 200" bash test.sh film.mp4)
set -euo pipefail
film=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")"
"${PY:-$PWD/venv/bin/python}" src/testframes.py "$film" ${FRAMES:-}
