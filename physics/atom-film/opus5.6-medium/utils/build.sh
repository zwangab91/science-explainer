#!/bin/bash
# Makes the film from start to finish: ./build.sh          (run ./setup.sh first)
#   REMAKE=1 ./build.sh       also runs the water simulation, records the narration and makes the sound and labels again
#   STEP=sound ./build.sh     runs one step only: prepare, sound, labels, render or encode (in that order; prepare is needed first)
# Result: what-if-you-were-an-atom.mp4 and .srt in this folder. Working files go to out/ and fin/.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
export FONTCONFIG_FILE=$PWD/fonts/fonts.conf PYTHONDONTWRITEBYTECODE=1
PY=${PY:-$PWD/venv/bin/python}; STEP=${STEP:-all}; REMAKE=${REMAKE:-}; J=${J:-4}
mkdir -p out fin
want(){ [ "$STEP" = all ] || [ "$STEP" = "$1" ]; }
timing(){ cp out/$1.json out/t.json; }   # t0 = as first recorded (pictures, music, labels); t1 = after the correction (captions)
FF="ffmpeg -nostdin -y -nostats -loglevel error"

if want prepare; then
  if [ -n "$REMAKE" ]; then
    g++ -O3 -march=native -ffast-math -fopenmp src/md.cpp -o md; ./md       # 512 water molecules: out/md.bin
    "$PY" src/tts.py af_heart 0.93                                            # first recording: out/narr.wav, out/t.json
    mv out/narr.wav out/narr0.wav; mv out/t.json out/t0.json
    "$PY" src/patch.py; cp out/t.json out/t1.json                             # three corrected lines set in: out/narr.wav
  else
    cp data/md.bin out/; cp data/times-first.json out/t0.json; cp data/times-final.json out/t1.json
  fi
  timing t0; "$PY" src/gen.py                                                 # sentence times for the renderer: src/times.h
  g++ -O3 -march=native -ffast-math src/main.cpp -o render
fi

if want sound; then
  if [ -n "$REMAKE" ]; then
    timing t0; "$PY" src/audio.py                                             # music, effects and voice: out/mix.wav
    $FF -i out/mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11:print_format=summary -ar 48000 out/final.wav
    "$PY" src/finish.py sound                                                 # 3.4 s of opening title: out/final2.wav
  else
    $FF -i audio/final-mix.flac -bitexact out/final2.wav
  fi
fi

if want labels; then
  if [ -n "$REMAKE" ]; then
    read -r A B C D < <("$PY" -c "import json;T=json.load(open('out/t0.json'));print(int((T['b3'][0]+2.5)*24)//2*2,int(T['b4'][1]*24)+2,int((T['n5'][0]+1.5)*24)//2*2,int((T['n5'][1]+.5)*24)+2)")
    ./render 320 180 lw > out/lw.txt                                        # width of view in each frame
    ./render 320 180 trk $A $B > out/trk1.txt & ./render 320 180 trk $C $D > out/trk2.txt; wait $!   # where "you" and the marble are
    timing t1; "$PY" src/ass.py; cp out/captions.srt out/captions-final.srt   # captions follow the corrected voice
    timing t0; "$PY" src/ass.py; cp out/captions-final.srt out/captions.srt   # labels follow the picture
    "$PY" src/finish.py labels                                                # out/o2.ass, out/captions2.srt
  else
    cp data/o2.ass out/; cp audio/subtitles.srt out/captions2.srt
  fi
  cp out/captions2.srt what-if-you-were-an-atom.srt
fi

if want render; then
  J=$J src/render.sh 1920 1080 12 fin 6049 50                               # 121 pieces of 50 frames; run it again to resume
fi

if want encode; then
  (cd fin; for f in [0-9]*.mkv; do echo "file '$f'"; done > l.txt)
  # -threads 6 is what ffmpeg chose on the 4-core machine; the count changes the encoder's choices slightly
  $FF -f concat -i fin/l.txt -i out/final2.wav -vf "tpad=start_duration=3.4:color=black,ass=out/o2.ass" -threads 6 -c:v libx264 -preset fast -crf 20 -maxrate 20M -bufsize 40M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart -shortest out/film.mp4
  # The sound is encoded once more on its own, as it was when the corrected voice was put into the finished film.
  $FF -i out/film.mp4 -i out/final2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest what-if-you-were-an-atom.mp4
fi
