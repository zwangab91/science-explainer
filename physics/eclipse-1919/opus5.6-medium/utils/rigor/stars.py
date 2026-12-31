import csv,json,re,numpy as np,runpy,io,contextlib
exec(open('rigor/phys.py').read().split("ra0,de0,_=")[0].split("print('== defl")[0]);from astropy.time import Time
def sunat(ut):
    t=Time('1919-05-29T'+ut,scale='tt')+20.7/86400*1
    s=get_sun(t);return s.ra.rad,s.dec.rad,959.63/s.distance.au
a0,d0,R0=sunat('12:01:00');o=[]
for r in csv.DictReader(open('cat/hyg.csv')):
    m=float(r['mag'])
    if m>9.6 or m<-5:continue
    ra=float(r['ra'])*np.pi/12;de=float(r['dec'])*np.pi/180
    ra+=float(r.get('pmra') or 0)/1000*(-80.6)/as_/np.cos(de);de+=float(r.get('pmdec') or 0)/1000*(-80.6)/as_
    c=np.sin(d0)*np.sin(de)+np.cos(d0)*np.cos(de)*np.cos(ra-a0)
    if c<np.cos(np.radians(60 if m<5.5 else 7)):continue
    x=-np.cos(de)*np.sin(ra-a0)/c*as_/R0;y=(np.cos(d0)*np.sin(de)-np.sin(d0)*np.cos(de)*np.cos(ra-a0))/c*as_/R0
    ci=float(r['ci']) if r['ci'] else .5
    o.append([round(x,4),round(y,4),m,round(ci,2),(r['bf'].strip() or r['proper']).strip()])
o.sort(key=lambda s:s[2]);json.dump(o,open('web/field.json','w'));print(len(o),R0,o[:6])
for s in json.load(open('web/seven.json')):
    i=min(o,key=lambda q:np.hypot(q[0]-s['x'],q[1]-s['y'])+.1*q[2]*0);print(s['no'],round(s['x'],3),round(s['y'],3),i)
