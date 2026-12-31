xargs -P4 -I{} sh -c 'if [ {} = 0 ]; then while [ ! -f glass/x4.jpg ]; do sleep 3; done; fi; LP_NUM_THREADS=1 python3 seg.py {} 7592' < order
echo finished
