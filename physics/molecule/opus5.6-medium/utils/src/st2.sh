for d in 1 4 16; do python3 src/cup.py frost $([ $d = 1 ] && echo 1.3 || echo 1.0) $d 36 $PWD/still/frost$d.png; done
echo alldone
