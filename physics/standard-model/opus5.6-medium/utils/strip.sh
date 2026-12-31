# strip.sh out segs... : 2.. frames per second contact sheet
o=$1; shift; rm -f /tmp/qq*.png; for k in $@; do ffmpeg -v error -y -i seg/$k.mp4 -vf "fps=2,scale=300:-1,tile=8x1" -frames:v 1 /tmp/qq$k.png & done; wait
python3 -c "
from PIL import Image;import glob,numpy as np,sys
f=sorted(glob.glob('/tmp/qq*.png'));Image.fromarray(np.concatenate([np.array(Image.open(x).convert('RGB')) for x in f])).save('$o',quality=93)"
