l=0; while sleep 3; do s=$(( ($(stat -c %s sim/srd.bin)-16)/637656 )); k=$((s/200)); [ $k -gt $l ] && { sleep 1; cp sim/srd.ck sim/srd.k$((k*200)); l=$k; echo $s $k; }; [ $s -gt 2700 ] && break; done
