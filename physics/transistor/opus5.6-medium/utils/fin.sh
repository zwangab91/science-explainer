# fin.sh "start end only" ... K workers
cd /root/w/app;K=$1;shift;for k in $(seq 0 $((K-1)));do (for r in "$@";do set -- $r;for a in 1 2 3;do node render.mjs out=/root/w/fr only=$3 w=1920 fps=24 start=$1 end=$2 n=$K k=$k && break;done;done) > ../f$k.log 2>&1 & done;wait;echo done
