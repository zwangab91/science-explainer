# Makes stars.json (right ascension, declination, magnitude, B-V color of 28,109 real stars) from the d3-celestial star list.
import json
g=json.load(open('inputs/stars.8.json'))['features'];o=[]
for f in g:
    p=f['properties']
    if p['mag']>=7.6: continue
    try: bv=float(p['bv'])
    except (ValueError,TypeError): bv=.6
    o.append([*f['geometry']['coordinates'],p['mag'],bv])
json.dump(o,open('stars.json','w'))
