# Split the world's population in half, again and again, always keeping the side with one chosen spot.
import numpy as np,json
a=np.load('sim/hex.npy');TX,TY=29.0265,41.0275   # a spot in Uskudar, Istanbul
rg=np.random.default_rng(7);lon,lat,p=a.T
# near the target: split hexagons into smaller lights, down to one light per person
kx=111.32*np.cos(np.radians(TY));ky=111.19;r=np.hypot((lon-TX)*kx,(lat-TY)*ky)
def split(m,per):
    n=np.maximum(1,np.round(p[m]/per)).astype(int);i=np.repeat(np.flatnonzero(m),n);w=np.repeat(p[m]/n,n)
    # uniform inside a hexagon about 0.46 km across its corners' radius
    R=.461;u=rg.random((len(i),3));k=rg.integers(0,3,len(i));e=np.array([[np.cos(t),np.sin(t)] for t in np.radians([10,130,250])])*R
    q=(u[:,:1]*e[k]+u[:,1:2]*e[(k+1)%3])+rg.normal(0,.17,(len(i),2));return np.stack([lon[i]+q[:,0]/kx,lat[i]+q[:,1]/ky,w],1)
r2=np.hypot((lon-12.4533)*111.32*np.cos(np.radians(41.9029)),(lat-41.9029)*ky);near=(r<9.8)|(r2<9.8);mid=~near&((r<60)|(r2<60));far=~near&~mid
# within 10 km: put every person inside a real building of their hexagon, more people in larger and taller ones
import pyarrow.parquet as pq,shapely
from scipy.spatial import cKDTree
import pyarrow as pa;B=pa.concat_tables([pq.read_table('sim/building.parquet'),pq.read_table('sim/rome_building.parquet')]);G=shapely.from_wkb(B['geometry'].to_numpy());ce=shapely.centroid(G);cx,cy=shapely.get_x(ce),shapely.get_y(ce)
fl=B['num_floors'].to_numpy(zero_copy_only=False).astype(float);hh=B['height'].to_numpy(zero_copy_only=False).astype(float);fl=np.where(np.isfinite(fl),fl,np.where(np.isfinite(hh),hh/3,4));wt=shapely.area(G)*kx*ky*np.clip(fl,1,30);sub=np.array(B['subtype'].to_pylist(),object);wt[(sub=='religious')|(wt/np.clip(fl,1,30)<30)]=1e-6
xy=np.stack([lon*kx,lat*ky],1);br=(r<11)|(r2<11);H=np.flatnonzero(br);dd,hi=cKDTree(xy[H]).query(np.stack([cx*kx,cy*ky],1));ok=dd<.6;hx=H[hi];od=np.argsort(np.where(ok,hx,1<<60),kind='stable');hs=hx[od][:ok.sum()]
def house():
    out=[];none=0
    for j in np.flatnonzero(near):
        n=int(round(p[j]));u,v=np.searchsorted(hs,[j,j+1])
        if n==0:continue
        if u==v:none+=n;q=rg.normal(0,.12,(n,2));out.append(np.stack([lon[j]+q[:,0]/kx,lat[j]+q[:,1]/ky,np.full(n,p[j]/n)],1));continue
        b=od[u:v];k=b[rg.choice(len(b),n,p=wt[b]/wt[b].sum())];bd=shapely.bounds(G[k]);X=cx[k].copy();Y=cy[k].copy();todo=np.arange(n)
        for _ in range(10):
            x=rg.uniform(bd[todo,0],bd[todo,2]);y=rg.uniform(bd[todo,1],bd[todo,3]);c=shapely.contains_xy(G[k[todo]],x,y);X[todo[c]]=x[c];Y[todo[c]]=y[c];todo=todo[~c]
            if not len(todo):break
        out.append(np.stack([X,Y,np.full(n,p[j]/n)],1))
    print('people without a building',none);return np.concatenate(out)
P=np.concatenate([np.stack([lon[far],lat[far],p[far]],1),split(mid,25),house()]);print(P.shape,P[:,2].sum())
lon,lat,p=P.T;d=np.full(len(P),255,np.uint8);b=[-180,180,-60,78];box=[b[:]];cut=[];al=np.arange(len(P));tot=p.sum();log=[]
for q in range(1,24):
    w=(b[1]-b[0])*np.cos(np.radians((b[2]+b[3])/2));h=b[3]-b[2];ax=0 if (q==1 or (q!=2 and w>h)) else 1
    x=(lon if ax==0 else lat)[al];o=np.argsort(x);c=np.cumsum(p[al][o]);i=np.searchsorted(c,c[-1]/2);v=(x[o[i]]+x[o[min(i+1,len(o)-1)]])/2
    hi=(TX if ax==0 else TY)>v;keep=(x>v)==hi;d[al[~keep]]=q;al=al[keep];b=b[:];b[(0 if hi else 1)+2*ax]=float(v);box.append(b);cut.append([ax,float(v),bool(hi)]);log.append(p[al].sum()/tot*2**q)
    print(q,'EW NS'.split()[ax],round(float(v),4),'east/north' if hi else 'west/south',len(al),int(p[al].sum()),round(log[-1],3),[round(x,3) for x in b])
json.dump(dict(t=[TX,TY],box=box,cut=cut),open('sim/kd.json','w'))
la,lo=np.radians(lat),np.radians(lon);o=np.lexsort((np.floor(lon/2),np.floor(lat/2)));X=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1)[o]
X.astype('f8').tofile('sim/xyz.bin');p[o].astype('f4').tofile('sim/pop.bin');d[o].tofile('sim/dep.bin')
