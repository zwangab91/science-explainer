import json,re
rows=json.load(open('/tmp/tp2/pace_rows.json'))
R={r[0]:r for r in rows}
segs=[('Hook and the trip','h1','t4'),('Light clock: why the tick is longer','c1','c3'),('Giant clock: the triangle, 5 and 3','c4','c5'),('Ball against light','k1','k4'),('Recap 10 and 6','c6','c6'),('The trouble: each finds the other slow','p1','p4'),('Counting birthday flashes','f1','m6'),('The turn, the odometer, straight path','g1','g5'),('Ada\'s sums: the missing years','j1','j1'),('"Now": two clocks, the slanted line, 8.2','n1','x4'),('Telescope against map','v1','v3'),('One map, two maps','x6','x6'),('Real experiments','r1','r2'),('Ending','e1','e3')]
ids=[r[0] for r in rows]
print('%-44s %7s %7s %5s %5s %6s %6s %5s %6s'%('segment','start','end','sec','words','wpm','wpm_in','nums','num/min'))
out=[]
for name,a,b in segs:
    i0=ids.index(a); i1=ids.index(b)
    rr=rows[i0:i1+1]
    t0=rr[0][1]; t1=rr[-1][2]; w=sum(r[3] for r in rr); n=sum(r[4] for r in rr); inside=sum(r[2]-r[1] for r in rr)
    def mmss(t): return '%d:%04.1f'%(t//60,t%60)
    print('%-44s %7s %7s %5.0f %5d %6.0f %6.0f %5d %6.1f'%(name,mmss(t0),mmss(t1),t1-t0,w,w/(t1-t0)*60,w/inside*60,n,n/(t1-t0)*60))
    out.append((name,mmss(t0),mmss(t1),round(t1-t0),w,round(w/(t1-t0)*60),round(w/inside*60),n))
json.dump(out,open('/tmp/tp2/segs2.json','w'))
# between-line gaps
gaps=[rows[i][1]-rows[i-1][2] for i in range(1,len(rows))]
import statistics as st
print('\nbetween-line gaps: n',len(gaps),'median %.2f mean %.2f min %.2f max %.2f'%(st.median(gaps),st.mean(gaps),min(gaps),max(gaps)),' share between 1.2 and 2.7 s: %.0f%%'%(100*sum(1 for g in gaps if 1.2<=g<=2.7)/len(gaps)))
