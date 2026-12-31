# coastlines (Natural Earth, public domain) and relief as grey pictures for the map
import json,numpy as np
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
def polys(f):
    for x in json.load(open('geo/'+f))['features']:
        g=x['geometry']
        if not g:continue
        for P in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):yield P
def lines(f):
    for x in json.load(open('geo/'+f))['features']:
        g=x['geometry']
        if g:yield from (g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']])
def ras(b,W,H,out):
    x0,x1,y0,y1=b;S=2;im=Image.new('L',(W*S,H*S),0);D=ImageDraw.Draw(im);f=lambda r:[((x-x0)/(x1-x0)*W*S,(y1-y)/(y1-y0)*H*S) for x,y,*_ in r]
    def hit(r):a=np.array([q[:2] for q in r]);return a[:,0].max()>x0 and a[:,0].min()<x1 and a[:,1].max()>y0 and a[:,1].min()<y1
    for fn in('ne_10m_land.geojson','ne_10m_minor_islands.geojson'):
        for P in polys(fn):
            if hit(P[0]):
                D.polygon(f(P[0]),fill=200)
                for h in P[1:]:D.polygon(f(h),fill=0)
    for P in polys('ne_10m_lakes.geojson'):
        if hit(P[0]):D.polygon(f(P[0]),fill=0)
    for l in lines('ne_10m_admin_0_boundary_lines_land.geojson'):
        if hit(l) and len(l)>1:D.line(f(l),fill=255,width=S+1)
    im.resize((W,H),Image.LANCZOS).save(out);np.asarray(Image.open(out)).tofile(out[:-4]+'.raw')
ras((-180,180,-90,90),12288,6144,'sim/l0.png');ras((18,40,33,45),8800,4800,'sim/l1.png');ras((4,22,35,48),7200,5200,'sim/l2.png')
t=Image.open('web/node_modules/three-globe/example/img/earth-topology.png').convert('L').resize((4096,2048));t.save('sim/topo.png');np.asarray(t).tofile('sim/topo.raw')
