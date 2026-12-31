cd /home/user/w/web0
for k in 0 1 2 3; do (for r in 1 2 3; do node render.mjs out=../fr w=1920 fps=30 start=0 end=242.4 n=4 k=$k && break; done) > ../fr$k.log 2>&1 & done; wait; echo done > ../fr.done
