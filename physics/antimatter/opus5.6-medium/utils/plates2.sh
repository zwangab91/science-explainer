cd ~/w; while pgrep -f p_kitchen.py >/dev/null; do sleep 1; done
P="rx=1920 spp=20 th=3"
for x in "p_bulb.py on=0" "p_bulb.py on=1" "p_desk.py shot=close" "p_lab.py" "p_hand.py" "p_desk.py shot=wide" "p_pet.py"; do nice ~/v/bin/python $x $P 2>&1 | grep -E --line-buffered '^R |Error ' ; done; echo ALLDONE
