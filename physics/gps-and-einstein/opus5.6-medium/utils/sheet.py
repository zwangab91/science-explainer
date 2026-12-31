import sys,glob;from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sorted(sys.argv[4:]);h=w*9//16
S=Image.new('RGB',(cols*w,-(-len(F)//cols)*h))
for i,f in enumerate(F):
    m=Image.open(f).resize((w,h));ImageDraw.Draw(m).text((6,4),f.split('/')[-1][1:-4],fill='yellow');S.paste(m,(i%cols*w,i//cols*h))
S.save(out)
