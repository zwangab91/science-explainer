# shared settings: always draw with Mesa's software renderer (llvmpipe), also on a machine with a graphics card
export LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe LP_NUM_THREADS=1
[ ! -f /usr/share/glvnd/egl_vendor.d/50_mesa.json ] || export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
PY=${PY:-$ROOT/venv/bin/python}
