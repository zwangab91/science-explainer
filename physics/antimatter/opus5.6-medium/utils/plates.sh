cd ~/w; mkdir -p hi; P="rx=2304 spp=28 th=3"
for x in "p_kitchen.py" "p_desk.py shot=close" "p_lab.py" "p_hand.py" "p_desk.py shot=wide" "p_pet.py" "p_bulb.py on=1" "p_bulb.py on=0"; do nice ~/v/bin/python $x $P 2>&1 | grep -E '^R |^\{|^\[|^T|^L|Error ' ; done
