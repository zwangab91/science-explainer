#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh   also records the narration again and rebuilds the sound mix
#   STEP="sound" ./build.sh   runs one step only: sound, render or encode
#   CHROME=/path/to/chrome    uses another Chrome
# Result: twin-paradox.mp4 and twin-paradox.srt in this folder.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD
export CHROME=${CHROME:-$ROOT/chrome-linux64/chrome} FONTCONFIG_FILE=$ROOT/fonts/fonts.conf
PY=${PY:-$ROOT/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}
cd src; mkdir -p a r
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  if [ -n "$REMAKE" ]; then
    $PY tts.py af_heart                    # narration: a/vo.wav, and the line timings cues.json
    node shot.mjs new events               # effect times, read out of the animation: events.json
    $PY music.py                           # music, effects and voice: a/mix.wav
    ffmpeg -y -nostats -loglevel error -i a/mix.wav -af "volume=2.8dB,aresample=192000,alimiter=limit=0.84:attack=4:release=80:level=0,aresample=48000,ebur128=peak=true:framelog=quiet" a/final.wav
  else
    ffmpeg -y -loglevel error -i ../audio/final-mix.flac a/final.wav
  fi
  python3 srt.py; cp sub.srt ../twin-paradox.srt   # captions, from cues.json
fi

if want render; then
  # Two timelines (see BUILD.md), each drawn in four parts at once. The part boundaries are those of the original.
  p=(); for i in 0 1 2 3; do node shot.mjs v2 video $((6944*i/4)) $((6944*(i+1)/4)) r/p$i.mp4 & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  p=(); for i in 0 1 2 3; do node shot.mjs new video $((4362+1485*i/4)) $((4362+1485*(i+1)/4)) r/n$i.mp4 & p+=($!); done; for q in "${p[@]}"; do wait $q; done
  for k in p n; do printf "file '%s'\n" ${k}{0,1,2,3}.mp4 > r/$k.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i r/$k.txt -c copy r/$k.mp4; done
fi

if want encode; then
  # Title card first, then the birthday scene, then the rest with the new section put in place.
  ffmpeg -y -loglevel error -i r/p.mp4 -i r/n.mp4 -i a/final.wav -i sub.srt -filter_complex "[0:v]split=4[a][b][c][d];[a]trim=start_frame=521:end_frame=615,setpts=PTS-STARTPTS[a1];[b]trim=end_frame=521,setpts=PTS-STARTPTS[b1];[c]trim=start_frame=615:end_frame=4362,setpts=PTS-STARTPTS[c1];[d]trim=start_frame=4674,setpts=PTS-STARTPTS[d1];[a1][b1][c1][1:v][d1]concat=n=5:v=1[v]" -map "[v]" -map 2:a -map 3 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -c:s mov_text -metadata:s:a:0 language=eng -metadata:s:s:0 language=eng -disposition:s:0 0 -metadata title="The Twin Paradox" -movflags +faststart ../twin-paradox.mp4
fi
