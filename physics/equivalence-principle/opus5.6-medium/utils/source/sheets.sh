# render 3 frames per shot at 480 wide, 3 workers
cd ~/film/web; rm -rf /tmp/p; node render.mjs out=/tmp/p w=480 fast=1 shots=1 list=0.1 > /tmp/shots.txt
python3 - <<'P'
import json,re
s=json.loads([l for l in open('/tmp/shots.txt') if l.startswith('[[')][0]);T=[]
for i,(t,n) in enumerate(s):
    e=s[i+1][0] if i+1<len(s) else 256
    T+=[round(t+(e-t)*k,2) for k in (.2,.55,.9)]
for k in range(4):open(f'/tmp/l{k}','w').write(','.join(map(str,T[k*len(T)//4:(k+1)*len(T)//4])))
P
for k in 0 1 2 3; do node render.mjs out=/tmp/p w=480 fast=1 list=$(cat /tmp/l$k) > /tmp/lg$k & done; wait; grep -hE 'ERR|LOG' /tmp/lg? | head; rm -f /tmp/p/t000.10.jpg
cd /tmp/p; ls | wc -l; ls *.jpg | split -l 30 - /tmp/grp_; for f in /tmp/grp_a?; do rm -rf /tmp/q; mkdir /tmp/q; cp $(cat $f) /tmp/q; ~/film/sheet.sh /tmp/q 6 480; cp /tmp/m.jpg $f.jpg; done
