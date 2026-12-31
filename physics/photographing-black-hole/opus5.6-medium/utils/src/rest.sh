#!/bin/bash
while pgrep -x go.sh >/dev/null; do sleep 3; done; ./go.sh 4 4 5 24 25 52 53 56 57
while [ ! -e plates/1_10.raw ] || pgrep -x plates.sh >/dev/null; do sleep 3; done; ./go.sh 4 29 30
