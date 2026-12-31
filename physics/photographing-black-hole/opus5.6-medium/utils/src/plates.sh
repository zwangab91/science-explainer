#!/bin/bash
# moon: 6.0 s, dishes: 5.4 s, 24 fps, in half-second pieces
(for i in $(seq 0 11); do echo 0 $i; done; for i in $(seq 0 10); do echo 1 $i; done) | nice -n 15 xargs -P3 -L1 bash -c 'f=plates/$0_$(printf %02d $1).raw; [ -e $f ] || { ./sdf $0 $(python3 -c "print($1*.5)") $(python3 -c "print($1*.5+.5)") 24 1920 1080 3 $f.t 4096 2048 4096 2048 && mv $f.t $f; }'
