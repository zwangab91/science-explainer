# worker: still-independent ranges first, then the rest once stills are done
python3 src/drive.py $1 $2
python3 src/drive.py 24 164; python3 src/drive.py 176 196; python3 src/drive.py 212 216
until grep -q alldone still/log; do sleep 5; done
python3 src/drive.py 0 227; echo workerdone
