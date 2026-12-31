#!/bin/bash
# Makes the film from start to finish. Run setup.sh first.
# REMAKE_VOICE=1 records the narration again, REMAKE_STILLS=1 renders the Blender stills again (about an hour),
# REMAKE_SOUND=1 makes the music and mix again. Without them the finished ones in this archive are used.
set -e;cd "$(dirname "$0")";R="$PWD"
python3 src/prep.py                                          # star list and star colours
[ -z "$REMAKE_VOICE" ] || (cd src && python3 vo.py)          # writes vo/vo.wav and src/cues.json
[ -z "$REMAKE_STILLS" ] || bash bl/stills.sh                 # writes pl/*.npy and bl/t/forest_*.exr
[ -z "$REMAKE_SOUND$REMAKE_VOICE" ] || (cd src && python3 audio.py && ffmpeg -y -v error -i ../vo/mix.wav -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 ../vo/mix.flac)
(cd src && python3 srt.py)                                   # subtitles
bash src/run.sh                                              # every frame, 2-second pieces, 4 at a time
bash src/enc.sh                                              # join, sound, final encode
python3 src/glitch.py "deliver/Olbers' Paradox.mp4"          # check for one-frame jumps
