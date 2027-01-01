# Earth map geometry: outlines, true areas on the sphere, Mercator and equal-area maps
from eng import *
import json,mapbox_earcut as ec
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
J=json.load(open(HERE+'/../assets/countries50m.geojson'))
def polys(sel,biggest=False):
    P=[]
    for f in J['features']:
        if sel(f['properties']):
            g=shape(f['geometry']);P+=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
    return P
def sph_area(p):
    # km^2, exact for the ring joined by straight lon-lat segments, finely cut
    a=np.array(p.exterior.coords);a=np.concatenate([np.linspace(a[i],a[i+1],12,endpoint=False) for i in range(len(a)-1)]+[a[-1:]]);lo,la=np.radians(a).T;A=abs(np.sum(np.diff(lo)*(np.sin(la[1:])+np.sin(la[:-1]))/2))*6371.0**2
    return A-sum(sph_area(Polygon(h)) for h in p.interiors)
GR=polys(lambda p:p['NAME']=='Greenland');AF=polys(lambda p:p['CONTINENT']=='Africa')
def mercy(la):return np.log(np.tan(np.pi/4+la/2))
LAM=np.radians(82)
def xyz(lo,la):return np.stack([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],-1)
def ll(p):return np.arctan2(p[...,0],p[...,2]),np.arcsin(np.clip(p[...,1],-1,1))
G0=(np.radians(-41.),np.radians(72.));
def slide(coords,lo1,la1):
    # rigid motion over the globe: turn to longitude 0, tip along the meridian, turn to the new longitude. No size change on the globe.
    lo,la=np.radians(np.array(coords)).T;p=xyz(lo-G0[0],la)@rot((1,0,0),0).T;a=la1-G0[1];p=p@rot((1,0,0),-a).T;lo2,la2=ll(p);return lo2+lo1,la2
if __name__=='__main__':
    g=sum(map(sph_area,GR));a=sum(map(sph_area,AF));print('Greenland %.3f M km2, Africa %.2f M km2, ratio %.2f'%(g/1e6,a/1e6,a/g))
    m=lambda P:sum(abs(Polygon([(np.radians(x),mercy(np.radians(y))) for x,y in p.exterior.coords]).area) for p in P)
    print('on the Mercator map Greenland/Africa',m(GR)/m(AF));big=max(GR,key=lambda p:p.area)
    for la in(72,40,0):
        lo2,la2=slide(big.exterior.coords,0,np.radians(la));print(la,'true area kept %.4f'%(sph_area(Polygon(np.degrees(np.stack([lo2,la2],1))))/sph_area(big)))
