while pgrep -f "seg.py" >/dev/null; do sleep 3; done
printf "%s\n" 6 7 8 15 16 20 | xargs -P3 -I{} nice -n 19 env LP_NUM_THREADS=1 python3 seg.py {} 7250
while ! grep -q ALLDONE pl/lv.log; do sleep 3; done
find pl/np -type l -delete
python3 pl/conv.py
echo CONV
printf "%s\n" 1 0 2 3 9 10 12 13 17 18 28 29 14 19 22 23 30 | xargs -P4 -I{} env LP_NUM_THREADS=1 python3 seg.py {} 7250
echo SEGDONE
