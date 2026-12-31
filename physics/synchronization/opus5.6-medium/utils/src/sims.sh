#!/bin/bash
# all simulations, about 2 minutes. Results go to web/sim
set -e; cd "$(dirname "$0")/sim"; mkdir -p ../web/sim; PY=../../venv/bin/python
g++ -O3 -o export export.cpp; g++ -O3 -o huy huy.cpp
./export ../web/sim > log.txt                                             # metronomes
./huy 300 600 10 2e-5 1900 30 300 300 ../web/sim/huy.bin > huy.txt        # Huygens' clocks
$PY swarm.py; $PY cells.py                                                # fireflies (seed 7), heart cells (seed 5)
cd ..; ../venv/bin/python heart.py                                        # heart shape
