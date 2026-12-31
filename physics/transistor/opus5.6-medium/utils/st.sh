cd /root/w/app; node render.mjs out=/root/w/st/$1 only=$1 list=$2 w=${3:-800} shots=1 2>&1 | tail -20
