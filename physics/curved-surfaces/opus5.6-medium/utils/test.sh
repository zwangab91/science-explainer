#!/bin/bash
# Draws six frames and compares them with the published film: bash test.sh "Curved Surfaces.mp4"
set -euo pipefail
F=$(readlink -f "$1"); cd "$(dirname "$(readlink -f "$0")")/src"; mkdir -p ../cache cache
../venv/bin/python test.py "$F"
