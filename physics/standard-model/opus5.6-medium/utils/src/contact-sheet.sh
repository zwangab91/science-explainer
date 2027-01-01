#!/bin/bash
# Run in src/: bash contact-sheet.sh out.jpg 005 006 ...   two pictures a second from each finished piece, one piece per row
set -euo pipefail
o=$1; shift; T=$(mktemp -d); for k in "$@"; do ffmpeg -v error -y -i "seg/$k.mp4" -vf "fps=2,scale=300:-1,tile=8x1" -frames:v 1 "$T/$k.png" & done; wait
"${PY:-../venv/bin/python}" - "$o" "$T" <<'P'
from PIL import Image;import glob,sys,numpy as np
Image.fromarray(np.concatenate([np.array(Image.open(x).convert('RGB')) for x in sorted(glob.glob(sys.argv[2]+'/*.png'))])).save(sys.argv[1],quality=93)
P
rm -r "$T"
