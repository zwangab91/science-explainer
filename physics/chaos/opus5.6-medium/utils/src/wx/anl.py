import xarray as xr,numpy as np
B='https://storage.googleapis.com/weatherbench2/datasets/'
h=xr.open_zarr(B+'hres_t0/2016-2022-6h-240x121_equiangular_with_poles_conservative.zarr',chunks=None,storage_options={});e=xr.open_zarr(B+'era5/1959-2023_01_10-6h-240x121_equiangular_with_poles_conservative.zarr',chunks=None)
for d in('2022-01-01T00','2022-04-01T00','2022-07-01T00','2022-10-01T00'):
    r=[]
    for lev in(850,500):
        a=h.temperature.sel(time=d,level=lev).load();b=e.temperature.sel(time=d,level=lev).load();D=a.values.squeeze()-b.transpose(*a.dims).values.squeeze();ax=a.dims.index('latitude');w=np.cos(np.radians(a.latitude.values));w=w if ax==1 else w[:,None]
        W=np.broadcast_to(w,D.shape);m=(D*W).sum()/W.sum();r.append((round(float(np.sqrt((D**2*W).sum()/W.sum())),2),round(float(m),2)))
    print(d,'T rms diff (mean) 850, 500 hPa:',r)
