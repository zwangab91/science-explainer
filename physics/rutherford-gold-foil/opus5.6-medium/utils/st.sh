#!/bin/bash
# st.sh name list [width] : stills in parallel by scene prefix
cd /home/user/w/app; node render.mjs out=/home/user/w/st/$1 only=$1 list=$2 w=${3:-960} 2>&1 | tail -20
