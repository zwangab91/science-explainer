#!/bin/bash
# Contact sheet of chosen moments: bash src/sheet.sh sheet.jpg columns t1 t2 ...   (times in seconds; run setup.sh first)
set -euo pipefail
out=$(realpath -m "$1"); c=$2; shift 2; cd "$(dirname "$(readlink -f "$0")")"; [ ! -d ../node/bin ] || export PATH="$PWD/../node/bin:$PATH"
export CHROME="${CHROME:-$PWD/../browser/chrome-headless-shell-linux64/chrome-headless-shell}"
d=$(mktemp -d); (cd web; S=.5 node render.mjs stills "$(echo $* | tr ' ' ,)" "$d")
ffmpeg -y -loglevel error -pattern_type glob -i "$d/*.jpg" -vf "scale=640:-1,tile=${c}x$((($#+c-1)/c))" -frames:v 1 "$out"; rm -r "$d"
