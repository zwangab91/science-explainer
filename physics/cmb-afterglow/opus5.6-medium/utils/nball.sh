cd /home/user/w
for k in 0 1 2; do (OMP_NUM_THREADS=1 python3 nbr.py rew web0/seq/rew 1920 30 $k 3; OMP_NUM_THREADS=1 python3 nbr.py web web0/seq/web 1920 30 $k 3) & done; wait; echo done
