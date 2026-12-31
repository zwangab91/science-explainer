#!/bin/bash
# all Blender pictures at the settings used in the film (q = share of 2560x1440, s = samples)
set -e
O="q=.75 s=40"
python3 lab.py cam=w q=.85 s=64
python3 lab.py cam=g $O; python3 lab.py cam=g pass=mag $O; python3 lab.py cam=j $O
python3 letter.py $O; python3 hertz.py cam=w $O; python3 hertz.py cam=c $O; python3 night.py $O
