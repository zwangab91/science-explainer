import sys,glob
from PIL import Image
fs=sorted(sys.argv[2:]);n=len(fs);c=int(__import__("os").environ.get("COL","3"));r=-(-n//c);im=Image.new('RGB',(640*c,360*r))
for i,f in enumerate(fs):im.paste(Image.open(f).resize((640,360),3),(i%c*640,i//c*360))
im.save(sys.argv[1],quality=88)
