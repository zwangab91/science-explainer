import xarray as xr,sys,numpy as np,pickle,neuralgcm,jax
import os
RES=os.environ.get('RES','2_8')
from dinosaur import horizontal_interpolation,spherical_harmonic,xarray_utils
date=sys.argv[1]
m=neuralgcm.PressureLevelModel.from_checkpoint(pickle.load(open(f'deterministic_{RES}_deg.pkl','rb')))
ds=xr.open_zarr('https://storage.googleapis.com/gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3',chunks=None)
d=ds[m.input_variables+m.forcing_variables].sel(time=[np.datetime64(date)]).load()
g=spherical_harmonic.Grid(latitude_nodes=d.sizes['latitude'],longitude_nodes=d.sizes['longitude'],latitude_spacing=xarray_utils.infer_latitude_spacing(d.latitude),longitude_offset=xarray_utils.infer_longitude_offset(d.longitude))
r=horizontal_interpolation.ConservativeRegridder(g,m.data_coords.horizontal,skipna=True)
e=xarray_utils.regrid(d,r);e=xarray_utils.fill_nan_with_nearest(e)
e.to_netcdf(f'ic{RES}_{date}.nc');print(e)
