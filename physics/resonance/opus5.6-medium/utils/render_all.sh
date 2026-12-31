#!/bin/bash
# renders every Blender picture into src/o (about 3.5 hours on 4 cores)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"/src/bl; PY=${PYTHON:-../../venv/bin/python}; [ -x "$PY" ] || PY=python3
r(){ "$PY" "$@"; }
r glass.py m=hero one=1 a=0 s=72 w=1920 force=1; mv ../o/test_hero.jpg ../o/hero0.jpg
r glass.py m=shat s=24 n=84                 # the film uses the first 74 pictures (0 to 73)
r glass.py m=top a=.5 n=31 s=24
r glass.py m=hero a=.2 n=7 s=40 w=1920
r meadow.py l=girl s=16 w=1920
r meadow.py l=dad s=16 w=1920 n=14
r meadow.py l=bg s=56 w=1920 force=1
r pend.py f=0 full=1 s=64 w=1920; mv ../o/pend/0000.jpg ../o/pendbg.jpg
r pend.py s=10 w=1280
r bridge.py m=tac s=12 w=1280
r bridge.py m=under s=64 w=1920
r bridge.py m=slide s=10 w=1280
r bridge.py m=still s=10 w=1280
r bridge.py m=crowd s=9 w=1280 n=248
r bridge.py m=calm s=9 w=1280 n=100
