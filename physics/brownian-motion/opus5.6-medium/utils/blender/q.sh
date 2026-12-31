while pgrep -f "desk.py q=1" >/dev/null; do sleep 2; done
for w in drop tray spoon glass perrin; do python3 small.py w=$w q=.9 s=56 name=$w 2>&1 | grep -E "DONE|PC|rror"; done; echo ALL
