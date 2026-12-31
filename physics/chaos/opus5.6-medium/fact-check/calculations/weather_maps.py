# How much do two of the best analyses of the same moment differ in temperature? ECMWF's operational analysis against ERA5, WeatherBench 2 copies.
# Needs xarray, zarr, fsspec, aiohttp. Run: python3 weather_maps.py
import xarray as xr,numpy as np
B='https://storage.googleapis.com/weatherbench2/datasets/'
h=xr.open_zarr(B+'hres_t0/2016-2022-6h-64x32_equiangular_conservative.zarr',chunks=None);e=xr.open_zarr(B+'era5/1959-2023_01_10-6h-64x32_equiangular_conservative.zarr',chunks=None)
D=['2021-01-15T12','2021-07-15T12','2022-02-10T12','2022-08-20T12'];lev=[300,500,700,850,925]
x=h.temperature.sel(time=D,level=lev).load();y=e.temperature.sel(time=D,level=lev).load().transpose(*x.dims);w=np.cos(np.radians(x.latitude))
r=np.sqrt((((x-y)**2)*w).mean(('latitude','longitude','time'))/w.mean());print('typical difference in C (5.6 degree boxes) at',dict(zip(lev,r.values.round(2))))
