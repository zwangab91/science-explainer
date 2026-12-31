# Do the film's first two lines really cut humanity in half?  Two different population sources.
# usage: python3 -I medians.py <kontur_population_20231101_r6.gpkg> <ne_10m_populated_places_simple.geojson> <ne_50m_admin_0_countries.geojson>
import sys,sqlite3,struct,json,collections,numpy as np
def median(x,p):
    o=np.argsort(x);c=np.cumsum(p[o]);return float(x[o][np.searchsorted(c,c[-1]/2)])
def report(n,lon,lat,p):
    t=p.sum();E=lon>73.4275;W=~E;N=lat>23.0108
    print(f'{n}: {t/1e9:.2f} billion people; median longitude {median(lon,p):.2f} E, then median latitude to the west {median(lat[W],p[W]):.2f} N')
    print(f'   film line 73.43 E: {100*p[E].sum()/t:.1f}% east;  film line 23.01 N: {100*p[W&N].sum()/p[W].sum():.1f}% of the west is north of it')
    for q,(a,b,c,d) in {3:(21.982,73.428,23.011,78),4:(21.982,73.428,34.577,78),7:(21.982,35.527,34.577,41.060),10:(28.838,29.137,39.636,41.060)}.items():
        s=p[(lon>a)&(lon<b)&(lat>c)&(lat<d)].sum()/t*2**q;print(f'   box after {q} answers holds {s:.3f} of its exact share 1/2^{q}')
c=sqlite3.connect(f'file:{sys.argv[1]}?mode=ro',uri=True);R=6378137.
a=np.array([(*struct.unpack_from('<4d',g,8),p) for g,p in c.execute('select geom,population from population')])
lon=np.degrees((a[:,0]+a[:,1])/2/R);lat=np.degrees(2*np.arctan(np.exp((a[:,2]+a[:,3])/2/R))-np.pi/2);report('Kontur 2023, hexagons of 36 square km',lon,lat,a[:,4])
# rough second source: census-type country totals (Natural Earth, 2019), shared out over each country's listed towns
C={f['properties']['ADM0_A3']:f['properties']['POP_EST'] for f in json.load(open(sys.argv[3]))['features']}
T=collections.defaultdict(list)
for f in json.load(open(sys.argv[2]))['features']:
    q=f['properties'];T[q['adm0_a3']].append((*f['geometry']['coordinates'][:2],max(q['pop_max'] or 0,1)))
o=[(x,y,z/sum(v[2] for v in T[k])*C[k]) for k in T if C.get(k) for x,y,z in T[k]];report('Country totals shared over towns (rough)',*np.array(o).T)
