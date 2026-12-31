# close-up ground pictures: water 0, land 128, buildings 255
import numpy as np,shapely,pyarrow.parquet as pq,cairo
rd=lambda f:shapely.from_wkb(np.concatenate([pq.read_table(f'sim/{p}{f}.parquet')['geometry'].to_numpy() for p in('','rome_')]))
gw=rd('water');gb=rd('building')
def ras(b,N,out):
    s=cairo.ImageSurface(cairo.FORMAT_A8,N,N);c=cairo.Context(s);c.set_source_rgba(0,0,0,128/255);c.paint();c.set_operator(cairo.OPERATOR_SOURCE);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);bx=shapely.box(b[0],b[2],b[1],b[3])
    for G,v in((gw,0.),(gb,1.)):
        for g in G[shapely.intersects(G,bx)]:
            for q in (g.geoms if hasattr(g,'geoms') else [g]):
                if q.geom_type!='Polygon':continue
                for r in [q.exterior,*q.interiors]:
                    a=np.asarray(r.coords);x=(a[:,0]-b[0])/(b[1]-b[0])*N;y=(b[3]-a[:,1])/(b[3]-b[2])*N;c.move_to(x[0],y[0])
                    for i in range(1,len(x)):c.line_to(x[i],y[i])
                    c.close_path()
                c.set_source_rgba(0,0,0,v);c.fill()
    s.flush();np.frombuffer(s.get_data(),np.uint8).reshape(N,-1)[:,:N].copy().tofile(out)
ras((28.90,29.16,40.93,41.12),12288,'sim/l3.raw');ras((29.0265-.014,29.0265+.014,41.0275-.0105,41.0275+.0105),8192,'sim/l4.raw');ras((12.425,12.485,41.880,41.925),8192,'sim/l5.raw')
ras((12.30,12.62,41.80,42.01),12288,'sim/l6.raw')
