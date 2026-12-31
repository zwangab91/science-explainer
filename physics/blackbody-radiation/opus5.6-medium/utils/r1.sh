cd ~/film/web
for k in 0 1; do ( for r in "83.875 99.983" "99.983 112.164" "115.301 138.538" "138.538 178.646" "178.646 217.553" "224.403 230.663"; do set -- $r; node render.mjs out=../fr fps=30 only=msd start=$1 end=$2 n=2 k=$k; done ) & done; wait; echo R1DONE
