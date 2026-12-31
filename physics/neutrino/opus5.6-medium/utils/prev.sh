cd /root/w/app; rm -rf ../pv; for k in 0 1 2 3; do node render.mjs out=../pv w=480 fps=4 start=0 end=236.8 n=4 k=$k > ../p$k.log 2>&1 & done; wait; cat ../p?.log; ls ../pv | wc -l
