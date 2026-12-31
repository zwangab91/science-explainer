# pv.sh dir width t1 t2 ...  (4 parallel workers)
cd /root/w/film/web; d=$1;w=$2;shift 2; rm -rf ../$d; T=("$@"); for k in 0 1 2 3; do l=""; for ((i=k;i<${#T[@]};i+=4)); do l="$l,${T[i]}"; done; [ -n "$l" ] && timeout 170 node render.mjs out=../$d w=$w list=${l#,} ${PVX} & done | grep -vE "404|init|Motion"; wait
