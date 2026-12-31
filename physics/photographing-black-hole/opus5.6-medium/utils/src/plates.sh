#!/bin/bash
# The two ray-traced shots, in half-second pieces of 12 frames: doughnut on the Moon (0, 6 s) and radio dishes (1, 5.5 s). $1 = workers.
# Finished pieces are kept, so it can be stopped and started again. Run from src/.
set -euo pipefail
mkdir -p plates; ./sdf 0 0 0 24 16 9 1 /dev/null 4096 2048 4096 2048; ./sdf 1 0 0 24 16 9 1 /dev/null 4096 2048 4096 2048   # no pictures: this only prepares the ground (cache/g*.bin) once, before the workers share it
{ for i in $(seq 0 11); do echo 0 $i; done; for i in $(seq 0 10); do echo 1 $i; done; } | xargs -P"$1" -L1 bash -c 'f=plates/$0_$(printf %02d $1).raw; [ -e $f ] || { ./sdf $0 $(awk "BEGIN{print $1*.5}") $(awk "BEGIN{print $1*.5+.5}") 24 1920 1080 3 $f.t 4096 2048 4096 2048 && mv $f.t $f; }'
