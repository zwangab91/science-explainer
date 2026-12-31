#!/bin/bash
# Checks behind the claims. Output is kept in checks.txt
cd "$(dirname "$0")"; g++ -O3 -o probe probe.cpp; g++ -O3 -o amp amp.cpp; g++ -O3 -o huy huy.cpp
{ echo "1. Does a bigger swing run later? One metronome on a fixed table, given a push:"; ./amp
echo; echo "2. 24 metronomes, other random starts (R = 1 means perfect step). Columns: seed, R at 30 s and at 60 s, rolling board / fixed board"
for s in 2 3 4 5 6 7 8 9; do a=$(./probe 24 800 0 5e-4 0 .002 $s 60 .24 1.73 .785 .5 | awk '/^t +(30|60)/{print $4}' | tr '\n' ' '); b=$(./probe 24 800 0 5e-4 1 .002 $s 60 .24 1.73 .785 .5 | awk '/^t +(30|60)/{print $4}' | tr '\n' ' '); echo "  $s   rolling $a  fixed $b"; done
echo; echo "3. Two metronomes starting almost opposite (170 degrees):"; ./probe 2 150 0 5e-4 0 0 1 48 .24 1.73 .785 .5 2.967 | grep dphi
echo; echo "4. Two clocks with equal-time pendulums on a heavy, lossy frame (180 degrees = exactly opposite), started 30, 90 and 5 degrees apart:"; for d in 30 90 5; do ./huy 300 600 10 2e-5 2400 $d 300 300 | awk 'NR%3==1'; echo; done; } > checks.txt
