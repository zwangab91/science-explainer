import sys,glob;from PIL import Image
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]);F=sorted(glob.glob(d+'/t*.jpg'));w=1920//c;h=w*9//16;im=Image.new('RGB',(w*c,h*-(-len(F)//c)))
for i,f in enumerate(F):im.paste(Image.open(f).resize((w,h)),(i%c*w,i//c*h))
im.save(o)
