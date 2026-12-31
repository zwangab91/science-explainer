# Lists labels whose end time is 99 s. win() returns 0 after its end time, so they vanish after 1:39.
import sys, re
fn=None
for i,l in enumerate(open(sys.argv[1]),1):
    m=re.match(r'def (s_\w+)',l)
    if m: fn=m.group(1)
    for w in re.finditer(r'win\(t,([^;]*?),99\)',l): print(i,fn,'...',l[max(0,w.start()-60):w.end()].strip())
