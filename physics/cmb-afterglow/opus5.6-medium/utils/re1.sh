cd /home/user/w/web0
for k in 0 1 2; do node render.mjs out=../fr w=1920 fps=30 start=62.7 end=90.5 force=1 n=3 k=$k > ../ra$k.log 2>&1 & done; wait; echo ok > ../re1.done
