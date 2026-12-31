import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as g
a=np.asarray(Image.open('/root/w/tx.png').convert('RGB')).astype(float)/255
H,W,_=a.shape;y,x=np.mgrid[0:H,0:W]/1.024
r,gn,b=a[...,0],a[...,1],a[...,2];L=a.mean(2)
blue=(b>r+.10)&(b>gn+.03)
torso=(x>322)&(x<678)&(y<806)
sl=((x<312)|(x>688))&(y>428)&(y<842)
shoe=(((x>228)&(x<326))|((x>674)&(x<772)))&(y>698)
hood=(x>296)&(x<704)&(y>=806)&blue
jk=(torso|(sl&~shoe)|hood)&~((L<.004))
blk=(L<.16)&~blue; gry=(~blue)&(L>=.16)
det=np.ones_like(L)
for m,ref in((blue&jk,b),(gry&jk,L),(blk&jk,L)):
    lo=g(ref*m,40)/np.maximum(g(m*1.,40),1e-3);d=ref/np.maximum(lo,1e-3);det[m]=np.clip(d,.6,1.35)[m] if ref is not L or m is not None else 1
det[blk&jk]=1
det=.5*det+.5*g(det,1.2)
out=a.copy();tan=np.array([.50,.41,.29])
out[jk]=(tan*det[...,None])[jk]
jeans=((x<312)|(x>688))&(y<462)
out[jeans]=(L[...,None]*np.array([1.05,.98,.86]))[jeans]
sh=((x>200)&(x<330)|(x>670)&(x<800))&(y>845)|shoe
out[sh]=out[sh]*np.array([.42,.30,.20])
Image.fromarray((out.clip(0,1)*255).astype('uint8')).save('/root/w/app/a/leo_body_color.jpg',quality=95)
Image.fromarray((out.clip(0,1)*255).astype('uint8')).resize((700,700)).save('/root/w/tx.jpg')
