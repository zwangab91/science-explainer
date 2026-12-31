while pgrep -f all.sh >/dev/null; do sleep 3; done
mkdir -p seg/old; for s in 010 011 012 013 015 016; do mv seg/$s.mp4 seg/old/; done
LP_NUM_THREADS=1 python3 seg.py 10 13 > seg/r0 2>&1 & LP_NUM_THREADS=1 python3 seg.py 11 12 > seg/r1 2>&1 & LP_NUM_THREADS=1 python3 seg.py 15 > seg/r2 2>&1 & LP_NUM_THREADS=1 python3 seg.py 16 > seg/r3 2>&1 & wait; touch seg/done
