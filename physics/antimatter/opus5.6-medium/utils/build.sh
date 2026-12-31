#!/bin/bash
# ./build.sh             whole film -> out/Antimatter.mp4
# ./build.sh frames N..  only single frames (numbers at 24 a second) -> out/frames/
# REMAKE=1 ./build.sh    also redo the simulation, the Blender stills, the voice and the sound mix
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT/src"; PY="${PY:-$ROOT/venv/bin/python}"
J="${JOBS:-4}"; mkdir -p hi cache audio plates seg "$ROOT/out"; RE="${REMAKE:-0}"
need(){ [ "$RE" = 1 ] || [ ! -s "$1" ]; }
# 1 voice
if need audio/vo.flac; then rm -f cache/v_*.npy; "$PY" vo.py; else ffmpeg -y -v error -i audio/vo.flac -c:a pcm_s16le audio/vo.wav; fi
# 2 scan simulation
if need cache/pet.npz; then "$PY" phys_pet.py; fi
# 3 Blender stills (the hand needs its mesh and skin relief first)
if need cache/hand.npz; then "$PY" hand_mesh.py; fi
if need hi/hand.exr; then "$PY" skin_tex.py; fi
K="rx=2304 spp=28 th=3"; P="rx=1920 spp=20 th=3"
if need hi/kitchen.exr || need hi/kitchen_fl.exr; then "$PY" p_kitchen.py $K; fi
if need hi/bulb_off.exr;   then "$PY" p_bulb.py on=0 $P; fi
if need hi/bulb_on.exr;    then "$PY" p_bulb.py on=1 $P; fi
if need hi/desk_close.exr; then "$PY" p_desk.py shot=close $P; fi
if need hi/lab.exr;        then "$PY" p_lab.py $P; fi
if need hi/hand.exr;       then "$PY" p_hand.py $P; fi
if need hi/desk_wide.exr;  then "$PY" p_desk.py shot=wide $P; fi
if need hi/pet.exr;        then "$PY" p_pet.py $P; fi
export LP_NUM_THREADS="${LP_NUM_THREADS:-1}"
if [ "${1:-}" = frames ]; then shift; "$PY" frames.py "$ROOT/out/frames" "$@"; exit; fi
# 4 sound mix: always recomputed from the narration (45 s, comes out the same); RECORDED_MIX=1 uses the saved 24-bit copy instead
if [ "${RECORDED_MIX:-0}" = 1 ]; then ffmpeg -y -v error -i audio/mix.flac -c:a pcm_f32le audio/mix.wav; else "$PY" audio.py; fi
# 5 picture: 70 pieces of 96 frames; finished pieces are kept, so a stopped run can go on
pids=(); for w in $(seq 0 $((J-1))); do "$PY" seg.py $(seq $w $J 69) & pids+=($!); done; for p in "${pids[@]}"; do wait "$p"; done
for i in $(seq -f %03g 0 69); do echo "file 'seg/$i.mp4'"; done > list.txt
# 6 join, encode, loudness
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -map 0:v -map 1:a \
 -c:v libx264 -preset fast -b:v 10M -maxrate 16M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
 -af "loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 256k -shortest -movflags +faststart "$ROOT/out/Antimatter.mp4"
# 7 captions
"$PY" srt.py; cp film.srt "$ROOT/out/Antimatter.srt"
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv "$ROOT/out/Antimatter.mp4"
