cd ~/film/web
for k in 0 1 2; do ( for r in "0 51.286" "112.1 115.4" "217.5 224.403" "230.6 239.433"; do set -- $r; node render.mjs out=../fr fps=30 start=$1 end=$2 n=3 k=$k; done ) & done; wait; echo R2DONE
