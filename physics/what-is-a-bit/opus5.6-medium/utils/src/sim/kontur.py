# read the world population hexagons: centre (lon,lat) and people
import sqlite3,numpy as np,struct,sys,time
from multiprocessing import Pool
F=sys.argv[1]
def job(r):
    c=sqlite3.connect(f'file:{F}?mode=ro',uri=True);g=c.execute("select geometry_columns.column_name from geometry_columns" if 0 else "select column_name from gpkg_geometry_columns").fetchone()[0]
    a=np.array([(*struct.unpack_from('<4d',b,8),p) for b,p in c.execute(f'select {g},population from population where rowid>=? and rowid<?',r)]).reshape(-1,5);R=6378137.
    lon=np.degrees((a[:,0]+a[:,1])/2/R);lat=np.degrees(2*np.arctan(np.exp((a[:,2]+a[:,3])/2/R))-np.pi/2);return np.stack([lon,lat,a[:,4]],1)
if __name__=='__main__':
    c=sqlite3.connect(f'file:{F}?mode=ro',uri=True);print(c.execute("select sql from sqlite_master where type='table'").fetchall()[-3:]);n=c.execute('select max(rowid) from population').fetchone()[0];print(n);b=next(c.execute('select * from population limit 1'));print([x if not isinstance(x,bytes) else x[:48].hex() for x in b])
    t=time.time();s=2000000
    with Pool(4) as p:o=np.concatenate(p.map(job,[(i,i+s) for i in range(0,n+1,s)],1))
    np.save('hex.npy',o);print(o.shape,o[:,2].sum(),o[:3],o.min(0),o.max(0),time.time()-t)
