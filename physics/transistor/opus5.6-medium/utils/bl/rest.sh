cd /root/w; while pgrep -f "plates.py sand" >/dev/null; do sleep 3; done; echo "sand ok"
for n in "chipm 2304 50" "chipw 2304 40" "title 1920 12"; do TH=4 python3 bl/plates.py $n 2>&1 | grep -E "DONE|rror:|line|^b|^g"; echo "$n ok"; done
