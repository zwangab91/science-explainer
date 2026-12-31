cd ~/w/app; for k in 0 1 2 3; do (until node render.mjs out=../fr w=1920 fps=30 start=0 end=229.65 n=4 k=$k; do sleep 1; done) > ../r$k.log 2>&1 & done; wait; echo done > ../fr.done
