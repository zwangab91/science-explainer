# real ground around Schiehallion, from the public AWS terrain tiles -> web/m/schie.bin (768x768 float32 metres)
import urllib.request,io,numpy as np,math;from PIL import Image
la,lo,z=56.6675,-4.1003,12;n=2**z;X=(lo+180)/360*n;Y=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
x0,y0=int(X)-1,int(Y)-1;A=np.zeros((768,768))
for i in range(3):
    for j in range(3):
        d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x0+i}/{y0+j}.png').read();a=np.asarray(Image.open(io.BytesIO(d)).convert('RGB'),float);A[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
A.astype('<f4').tofile('web/m/schie.bin')
