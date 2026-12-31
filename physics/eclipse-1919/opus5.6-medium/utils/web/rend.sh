for k in 0 1 2 3; do node render.mjs out=/root/f/fr w=1920 fps=24 start=0 end=257.0 n=4 k=$k > /tmp/r$k.log 2>&1 & done; wait
