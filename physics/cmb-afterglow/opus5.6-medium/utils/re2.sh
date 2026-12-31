cd /home/user/w/web0
for k in 0 1 2 3; do (for r in "162.6 178.7" "181 189" "199.1 210.8"; do set -- $r; node render.mjs out=../fr w=1920 fps=30 start=$1 end=$2 force=1 n=4 k=$k; done > ../rb$k.log 2>&1) & done; wait; echo ok > ../re2.done
