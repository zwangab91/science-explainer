cd ~/film/web; for k in 0 1 2 3; do node render.mjs out=../fr w=1920 fps=30 start=0 end=245.57 n=4 k=$k > ../r$k.log 2>&1 & done; wait; echo done > ../fr.done
