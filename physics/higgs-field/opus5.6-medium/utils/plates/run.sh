python3 apple.py what=cut res=2160 spp=40 th=2 > c.log 2>&1 &
(python3 apple.py what=scale res=1080 spp=64 th=2; python3 apple.py what=table res=1080 spp=48 th=2; python3 apple.py what=both res=1080 spp=64 th=2) > s.log 2>&1 &
wait
