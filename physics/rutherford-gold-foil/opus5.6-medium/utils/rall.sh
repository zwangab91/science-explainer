cd /home/user/w/app; for k in 0 1 2 3; do (for a in 1 2 3; do node render.mjs out=../fr w=1920 fps=30 start=0 end=241.7 n=4 k=$k && break; done) > ../r$k.log 2>&1 & done; wait; echo done > ../fr.done
