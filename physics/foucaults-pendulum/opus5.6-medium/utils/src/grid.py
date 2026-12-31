import sys;from PIL import Image
o=sys.argv[1];c=int(sys.argv[2]);fs=sys.argv[3:];im=[Image.open(f) for f in fs];w=int(1920//c);h=w*9//16;O=Image.new('RGB',(w*c,h*(-(-len(im)//c))))
for i,m in enumerate(im):O.paste(m.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
O.save(o,quality=90)
