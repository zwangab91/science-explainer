#!/bin/bash
# Everything the frames need: numbers, sky, stars, milk, Blender pictures, narration, music.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; export PATH="$PWD/venv/bin:$PATH"; cd src; mkdir -p a cache out seg bl/t bl/log audio
[ -n "${REMAKE_NUMBERS:-}" ] && python3 rigor/phys.py
[ -f a/noise.npy ] || python3 pre.py
[ -f a/cell5.npy ] || python3 sky.py
[ -f a/mw5.npy ] || python3 milkyway.py
if [ -z "${REMAKE_PICTURES:-}" ]; then python3 pics.py unpack pictures; else
 python3 bl/hand.py q=1.5 s=40 t=4; python3 bl/plate.py do=orange s=40 t=4; python3 bl/plate.py do=tel s=48 t=4
 python3 bl/plate.py do=milk s=40 t=4; python3 bl/plate.py do=pot s=40 t=4; rm -f a/hall_??.npz; fi
# The tea hall: 24 pictures. Unpack hall-pictures.tar beside this folder (tar xf hall-pictures.tar -C .., with the archive here) to skip the drawing (about 50 min on 4 cores).
cp hall_t.json a/
if [ ! -f a/hall_23.npz ]; then python3 bl/hallanim.py s=16 t=4 keys=0,4; python3 bl/hallanim.py s=9 t=4; fi
if [ -n "${REMAKE_VOICE:-}" ]; then rm -f cache/v_*; python3 vo.py; else [ -f audio/vo.wav ] || ffmpeg -y -loglevel error -i ../audio/vo.flac -c:a pcm_s16le audio/vo.wav; fi
[ -f audio/mix.wav ] || python3 audio.py
python3 srt.py
