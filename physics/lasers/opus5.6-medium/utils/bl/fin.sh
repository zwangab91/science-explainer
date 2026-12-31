cd ~/w/bl; mkdir -p log
r(){ python3 $* q=.8 s=36 t=4 > "log/$(echo $*|tr ' =' '__').log" 2>&1; echo "$* $(date +%T)" >> log/done; }
r maiman.py; r desk.py; r lrrr.py; r dome.py; r small.py w=bar; r small.py w=fibre; r small.py w=steel
