import sys,glob,os
from PIL import Image,ImageDraw,ImageFont
f=sys.argv[1]; W,H=640,360; C,R=3,4
fs=sorted(glob.glob(f'fr/{f}_*.jpg')); fs=[x for x in fs if (float(os.path.basename(x)[len(f)+1:-4])*100-125)%250<1]
font=ImageFont.load_default(26)
for i in range(0,len(fs),C*R):
    S=Image.new('RGB',(C*W,R*H))
    for j,x in enumerate(fs[i:i+C*R]):
        im=Image.open(x).resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(im)
        t=float(os.path.basename(x)[len(f)+1:-4]); s=f'{int(t//60)}:{t%60:05.2f}'
        d.rectangle([0,0,105,30],fill=(0,0,0)); d.text((4,0),s,font=font,fill=(255,255,0))
        S.paste(im,((j%C)*W,(j//C)*H))
    S.save(f'sheets/{f}_{i//(C*R):02d}.jpg',quality=85)
