cd ~/w/app; rm -rf ../pv; for k in 0 1 2 3; do node render.mjs out=../pv w=480 fps=${1:-1} start=0 end=229.6 n=4 k=$k & done; wait
