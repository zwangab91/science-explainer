#!/bin/bash
# all 5,330 frames with 4 browsers; frames already in fr/ are skipped
cd "$(dirname "$0")/web"; for k in 0 1 2 3; do node render.mjs out=../fr w=1920 fps=24 start=0 end=222.1 n=4 k=$k & done; wait
