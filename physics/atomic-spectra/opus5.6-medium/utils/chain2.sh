while pgrep -f "run.sh 0 1 2" >/dev/null; do sleep 2; done
bash run.sh 1 9 10 11
while ! grep -q ALLDONE plates.log; do sleep 2; done
bash run.sh 3 4 7 8 26
python3 plates.py marbles amb 2880 32 > marb.log 2>&1
bash run.sh 27 28 29 33 34
echo CHAINDONE
