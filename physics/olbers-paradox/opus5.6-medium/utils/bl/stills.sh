#!/bin/bash
# every Blender still, in order
cd "$(dirname "$0")";mkdir -p log t ../pl
for p in "lan s=64" "vis s=32" "dome s=48";do python3 lake.py cam=w pass=$p apart=1;python3 lake.py cam=c pass=$p;done
python3 lake.py cam=w pass=dusk s=48 apart=1
for p in win lan;do python3 win.py pass=$p s=96;done
python3 forest.py q=.9 s=36;python3 forest.py pass=ground q=.9 s=36;python3 book.py s=100
