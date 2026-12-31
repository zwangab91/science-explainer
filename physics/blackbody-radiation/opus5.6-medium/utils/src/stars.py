# web/stars.json from the Yale Bright Star Catalogue (bsc5-short.json): the part of the sky around Orion.
# Each row: right ascension, declination (degrees), brightness, temperature (K). Betelgeuse and Rigel get measured temperatures.
import json,re
o=[]
for r in json.load(open('../models/bsc5-short.json')):
    if not r.get('RA') or not r.get('K'):continue
    a=[float(x) for x in re.findall(r'[\d.]+',r['RA'])];d=[float(x) for x in re.findall(r'[\d.]+',r['Dec'])]
    ra=15*(a[0]+a[1]/60+a[2]/3600);de=(d[0]+d[1]/60+d[2]/3600)*(-1 if r['Dec'][0] in '-\u2212' else 1)
    if not(22<ra<146 and -46<de<44):continue
    s=[round(ra,4),round(de,4),float(r['V']),int(r['K'])]
    if r['HR']=='1713':s[3:]=[12100,'R']
    if r['HR']=='2061':s[3:]=[3600,'B']
    o.append(s)
o.sort(key=lambda s:s[2]);json.dump(o,open('web/stars.json','w'));print(len(o),'stars')
