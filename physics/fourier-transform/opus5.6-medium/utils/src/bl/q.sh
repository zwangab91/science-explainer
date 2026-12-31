#!/bin/bash
# final café layers
for v in w c; do for l in fg scr room pa pb; do python3 cafe.py view=$v lay=$l q=.9 s=$([ $l = fg ] && echo 128 || echo 192) t=${T:-4} | tail -1; done; done
