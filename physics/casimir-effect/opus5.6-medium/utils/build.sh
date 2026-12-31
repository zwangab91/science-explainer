#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also records the narration again and rebuilds the sound mix
#   STEP=sound ./build.sh     runs one step only: sound, render or encode
#   CHROME=/path/to/shell     uses another headless Chrome
# Result: casimir-effect.mp4 and casimir-effect.srt in this folder. Working files go to work/.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; ROOT=$PWD; W=$ROOT/work; mkdir -p "$W"
export CHROME=${CHROME:-$ROOT/browser/chrome-headless-shell-linux64/chrome-headless-shell} FONTCONFIG_FILE=$ROOT/fonts/system/fonts.conf
PY=$ROOT/venv/bin/python; STEP=${STEP:-all}
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }

if want sound; then
  cd "$ROOT/src/tts"
  if [ -n "${REMAKE:-}" ]; then
    $PY narr.py                              # narration: work/narr.wav, and sentence times: work/cues.json
    cmp "$W/cues.json" ../web/cues.json || echo "note: the new recording has other timings than the film; the film's own timings are kept"
    $PY music.py                             # music, effects and voice: work/mix.wav
    ffmpeg -y -v error -i "$W/mix.wav" -af "volume=4.2dB,alimiter=limit=0.84:attack=3:release=80:level=false" -ar 48000 "$W/final.wav"
  else
    ffmpeg -y -v error -i "$ROOT/audio/final-mix.flac" "$W/final.wav"
  fi
  $PY srt.py; cp "$W/captions.srt" "$ROOT/casimir-effect.srt"
fi

if want render; then
  cd "$ROOT/src/web"
  # out name, timeline, first frame, end frame. Boundaries are those of the original parts (see BUILD.md). Four at a time.
  printf '%s\n' "old0 first 0 2103" "old1 first 2103 4207" "old2 first 4207 6311" "old3 first 6311 8415" \
    "a final 0 290" "b final 290 575" "c bright 575 857" "d final 6165 6416" "e final 636 690" "f final 7312 7360" \
    "g1 final 4625 4820" "g2 final 4820 5016" "g3 final 5016 5212" |
  xargs -P "${JOBS:-4}" -L 1 sh -c '"$0" render.py "$3" video "$1/$2.mp4" "$4" "$5"' "$PY" "$W"
  printf "file '%s'\n" old{0,1,2,3}.mp4 > "$W/old.txt"; ffmpeg -y -v error -f concat -safe 0 -i "$W/old.txt" -c copy "$W/old.mp4"
fi

if want encode; then
  cd "$W"
  s=setpts=PTS-STARTPTS
  ffmpeg -y -v error -i a.mp4 -i b.mp4 -i c.mp4 -i e.mp4 -i old.mp4 -i g1.mp4 -i g2.mp4 -i g3.mp4 -i d.mp4 -i f.mp4 -i final.wav -filter_complex \
    "[2:v]split=2[c1][c2];[4:v]split=4[f1][f2][f3][f4];[c1]trim=end_frame=61,$s[c1];[c2]trim=start_frame=115:end_frame=282,$s[c2];[f1]trim=start_frame=773:end_frame=4541,$s[f1];[f2]trim=start_frame=5128:end_frame=6081,$s[f2];[f3]trim=start_frame=6332:end_frame=7228,$s[f3];[f4]trim=start_frame=7276,$s[f4];[0:v][1:v][c1][3:v][c2][f1][5:v][6:v][7:v][f2][8:v][f3][9:v][f4]concat=n=14:v=1:a=0[v]" \
    -map "[v]" -map 10:a -c:v libx264 -preset medium -crf 20 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart "$ROOT/casimir-effect.mp4"
  echo "made $ROOT/casimir-effect.mp4"
fi
