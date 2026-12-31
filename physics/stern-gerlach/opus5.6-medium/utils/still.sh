#!/bin/bash
# still.sh name prefix times [w]
cd ~/w/app; rm -rf ~/w/st/$1; node render.mjs out=$HOME/w/st/$1 only=$2 list=$3 w=${4:-960} 2>&1 | grep -E 'ERR|LOG|timeout|init' | head -8
