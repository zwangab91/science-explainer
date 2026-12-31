cd ~/w/bl; while pgrep -f "maiman.py q=.8" >/dev/null; do sleep 2; done; echo mai $(date +%T) >> log/done
r(){ python3 $* q=.75 s=24 t=4 > "log/$(echo $*|tr ' =' '__').log" 2>&1; echo "$* $(date +%T)" >> log/done; }
r lrrr.py; r dome.py; r desk.py; r small.py w=bar; r small.py w=fibre; r small.py w=steel; echo ALL >> log/done
