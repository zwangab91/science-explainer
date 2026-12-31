export OMP_NUM_THREADS=1 LP_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
(python3 tset.py ball mri & python3 tset.py ring coil & python3 tset.py leiden bowl & python3 tset.py atoms & wait)
python3 - <<'P'
from PIL import Image
n=['ball','ring','coil','leiden','bowl','mri','atoms'];S=Image.new('RGB',(1920,2160))
for i,k in enumerate(n):S.paste(Image.open(f'out/s_{k}.jpg'),(960*(i%2),540*(i//2)))
S.save('out/sets.jpg')
P
