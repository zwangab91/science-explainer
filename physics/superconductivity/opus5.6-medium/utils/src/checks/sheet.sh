# sheet.sh out.jpg t1 t2 ... : low-quality stills in parallel, 3 per row
export OMP_NUM_THREADS=1 LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true
o=$1;shift;rm -f out/st_*.jpg;printf '%s\n' "$@" | xargs -P4 -n $((($#+3)/4)) python3 still.py -l 2>&1 | grep -v Warn
python3 - $o <<'P'
import glob,sys;from PIL import Image,ImageDraw
f=sorted(glob.glob('out/st_*.jpg'));S=Image.new('RGB',(1920,360*((len(f)+2)//3)))
for i,p in enumerate(f): S.paste(Image.open(p).resize((640,360)),(640*(i%3),360*(i//3)));ImageDraw.Draw(S).text((640*(i%3)+6,360*(i//3)+4),p[-11:-4],fill='white')
S.save(sys.argv[1],quality=88)
P
