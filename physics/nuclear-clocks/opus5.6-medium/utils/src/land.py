# dotted land map from world-atlas 2.0.2 land-110m.json (Natural Earth, public domain): python3 land.py land-110m.json
import json,sys,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import binary_opening
t=json.load(open(sys.argv[1]));sc,tr=t['transform']['scale'],t['transform']['translate'];A=[np.cumsum(np.array(a),0)*sc+tr for a in t['arcs']]
W,H=2880,1440;im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
for g in t['objects']['land']['geometries']:
    for poly in(g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]):
        for j,r in enumerate(poly):
            p=np.concatenate([A[i] if i>=0 else A[~i][::-1] for i in r]);d.polygon([((x+180)/360*W,(90-y)/180*H) for x,y in p],fill=0 if j else 255)
m=binary_opening(np.asarray(im)>0,np.ones((5,5)));n=60000;i=np.arange(n)+.5;z=1-2*i/n;ph=i*np.pi*(3-5**.5);lat=np.degrees(np.arcsin(z));lon=(np.degrees(ph)+180)%360-180
k=m[np.clip(((90-lat)/180*H).astype(int),0,H-1),np.clip(((lon+180)/360*W).astype(int),0,W-1)];np.savez_compressed('land.npz',lon=lon[k].astype('f4'),lat=lat[k].astype('f4'))
