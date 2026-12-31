cd ~/w/web; P=$1; N=${2:-3}
for k in $(seq 0 $((N-1))); do (for r in 1 2 3; do node render.mjs out=../fr w=1920 fps=24 start=0 end=242.78 n=$N k=$k plate=$P >> /tmp/r$P$k.log 2>&1 && break; done) & done; wait; echo "render $P done $(date +%T)" >> /tmp/rdone
