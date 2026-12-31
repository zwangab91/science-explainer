#!/bin/bash
# level the sound mix to -14.5 LUFS (two-pass, linear)
set -e
L=$(ffmpeg -hide_banner -i audio/mix.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
eval $(echo "$L" | python3 -c "
import json,sys;d=json.load(sys.stdin);print(f\"A={d['input_i']} B={d['input_tp']} C={d['input_lra']} D={d['input_thresh']} O={d['target_offset']}\")")
ffmpeg -v error -y -i audio/mix.wav -af "loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I=$A:measured_TP=$B:measured_LRA=$C:measured_thresh=$D:offset=$O:linear=true" -ar 48000 audio/final.wav
