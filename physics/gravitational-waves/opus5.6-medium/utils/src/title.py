# opening title, composited inside the merged black hole's shadow (frames 0..239)
import subprocess; from eng import *
S=WORK+'seg3/';O=WORK+'title/'; os.makedirs(O,exist_ok=True)
for s in (0,60,120,180):
    c=cv2.VideoCapture(f'{S}{s:05d}.mp4'); ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-threads','6','-crf','9','-pix_fmt','yuv420p',f'{O}{s:05d}.mp4'],stdin=subprocess.PIPE)
    i=s
    while True:
        ok,x=c.read()
        if not ok: break
        t=i/24; a=float(ss(2.25,3.1,t)*(1-ss(6.0,6.9,t)))
        y=x[...,::-1].astype(f32)/255
        if a>0:
            cy=Hh/2-4; tr=9+2.0*(t-2.2)
            for k,(w_,sz) in enumerate((('GRAVITATIONAL',60),('WAVES',60))): text(y,w_,W/2+3,cy+(-44 if k==0 else 44),sz,a,'Light',(1,1,1),'mm',12)
        ff.stdin.write((np.clip(y,0,1)*255+.5).astype(np.uint8).tobytes()); i+=1
        if i==86: cv2.imwrite(WORK+'title.jpg',(y[...,::-1]*255).astype(np.uint8))
    ff.stdin.close(); ff.wait()
