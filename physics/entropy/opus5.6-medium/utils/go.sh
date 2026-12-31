# render the frame ranges given in $1 with $2 workers
cd /root/w/film/web
for r in $(python3 -c "import json;print(' '.join(f'{a}:{b}' for a,b in json.load(open('../$1'))))"); do a=${r%:*}; b=${r#*:}
 for k in $(seq 0 $(($2-1))); do nice -n 6 node render.mjs out=/root/w/film/fr fps=24 start=$(python3 -c "print($a/24)") end=$(python3 -c "print($b/24)") n=$2 k=$k & done; wait; done; echo done $1
