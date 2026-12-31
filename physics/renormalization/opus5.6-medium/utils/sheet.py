import sys;from PIL import Image
f=sys.argv[2:];n=2;w=960;h=540;S=Image.new('RGB',(w*n,h*((len(f)+n-1)//n)))
for i,x in enumerate(f):S.paste(Image.open(x).resize((w,h)),((i%n)*w,i//n*h))
S.save(sys.argv[1],quality=88)
