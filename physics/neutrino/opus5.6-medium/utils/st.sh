#!/bin/bash
# st.sh outdir times width [only...]
cd /root/w/app; rm -rf ../st/$1; timeout 200 node render.mjs out=../st/$1 only=${4:-$1} list=$2 w=${3:-960} 2>&1 | grep -v "^[0-9.]* [0-9]*$" | tail -12
