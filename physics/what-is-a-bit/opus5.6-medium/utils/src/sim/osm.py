# real buildings and water around the chosen spot, from Overture Maps (OpenStreetMap and others) on Amazon's open data
import pyarrow.fs as pf,pyarrow.parquet as pq,pyarrow as pa,sys,concurrent.futures as cf,time
REL=sys.argv[1];s=pf.S3FileSystem(anonymous=True,region='us-west-2');B=tuple(float(x) for x in sys.argv[2].split(','));O=sys.argv[3]
def one(path,cols):
    f=pq.ParquetFile(s.open_input_file(path));m=f.metadata;n=[m.schema.column(i).path for i in range(m.num_columns)];ix={k:n.index('bbox.'+k) for k in('xmin','xmax','ymin','ymax')};out=[]
    for g in range(m.num_row_groups):
        r=m.row_group(g);z=lambda k:r.column(ix[k]).statistics
        if z('xmin').min<B[1] and z('xmax').max>B[0] and z('ymin').min<B[3] and z('ymax').max>B[2]:out.append(f.read_row_group(g,columns=cols))
    return out
for th,ty,cols in(('buildings','building',['geometry','bbox','height','num_floors','subtype','class']),('base','water',['geometry','bbox','class','subtype'])):
    t=time.time();fs=[x.path for x in s.get_file_info(pf.FileSelector(f'overturemaps-us-west-2/release/{REL}/theme={th}/type={ty}')) if x.path.endswith('parquet')];print(ty,len(fs),flush=True)
    with cf.ThreadPoolExecutor(32) as p:T=[y for x in p.map(lambda q:one(q,cols),fs) for y in x]
    T=pa.concat_tables(T);b=T['bbox'].combine_chunks();import numpy as np;g=lambda k:b.field(k).to_numpy(zero_copy_only=False);k=(g('xmin')<B[1])&(g('xmax')>B[0])&(g('ymin')<B[3])&(g('ymax')>B[2]);T=T.filter(pa.array(k));print(ty,T.num_rows,time.time()-t,flush=True);pq.write_table(T,f'sim/{O}{ty}.parquet')
