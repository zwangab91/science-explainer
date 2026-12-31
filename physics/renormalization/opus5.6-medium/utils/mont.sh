for k in $@; do ffmpeg -y -loglevel error -i seg/$(printf %03d $k).mp4 -vf "fps=1,scale=480:-1,tile=4x2" -frames:v 1 m_$k.jpg & done; wait
python3 -c "
import sys;from PIL import Image
I=[Image.open(f'm_{k}.jpg') for k in sys.argv[1:]];w,h=I[0].size;O=Image.new('RGB',(w,h*len(I)))
for i,a in enumerate(I):O.paste(a,(0,h*i))
O.save('mm.jpg')" $@
