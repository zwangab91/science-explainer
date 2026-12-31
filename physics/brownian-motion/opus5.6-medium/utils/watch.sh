# watch.sh K0 K1 : contact sheet, 3 frames a piece
cd /root/bm; rm -rf /tmp/w; mkdir /tmp/w; for k in $(seq $1 $2); do f=$(printf 'seg/%03d.mp4' $k); [ -f $f ] && ffmpeg -loglevel error -y -i $f -vf "select='not(mod(n-8,16))',scale=384:-1" -fps_mode vfr /tmp/w/$(printf %03d $k)_%d.png; done
python3 - <<'P'
import glob;from PIL import Image
g=sorted(glob.glob('/tmp/w/*'));c=6;W=Image.new('RGB',(384*c,216*((len(g)+c-1)//c)))
for i,p in enumerate(g):W.paste(Image.open(p),((i%c)*384,i//c*216))
W.save('/tmp/w.jpg',quality=85)
P
