#!/bin/bash
# All flow simulations, one after another; finished ones are kept. The number of threads is fixed for each,
# because sums are added in a different order with another number, and turbulence amplifies the last digit.
cd "$(dirname "$0")"; mkdir -p sim
run(){ export OMP_NUM_THREADS=$1; n=$2; shift 2; [ -f sim/$n.done ] || { ./lbm "$@" > sim/$n.log && touch sim/$n.done; }; }
run 3 pipeslow pipe 500 42 9 12000 13500 200 20 sim/pipeslow .3
run 4 rings rings 320 128 3000 360 12
run 4 pour pour 0 sim/pour 945
run 4 box box 224 900 2800 300 8
run 3 pipe pipe 4500 64 9 2300 7800 640 30 sim/pipe .3
run 3 pour2 pour 0.5 sim/pour2 660
run 3 stir stir 215
