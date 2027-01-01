import sys,glob;from PIL import Image
fs=sorted(sys.argv[2:]);c=2 if len(fs)<=6 else 3;w=1900//c;h=w*9//16;r=-(-len(fs)//c);s=Image.new('RGB',(w*c,h*r))
for i,f in enumerate(fs): s.paste(Image.open(f).resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
s.save(sys.argv[1],quality=88)
