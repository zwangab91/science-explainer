#!/bin/bash
# full film: 1920x1080, 24 frames a second, 4 workers
cd "$(dirname "$0")/web"; for k in 0 1 2 3; do (for r in 1 2 3; do node render.mjs out=../fr w=1920 fps=24 start=0 end=259.94 n=4 k=$k > ../log$k.txt 2>&1 && break; done) & done; wait; echo done > ../rdone
