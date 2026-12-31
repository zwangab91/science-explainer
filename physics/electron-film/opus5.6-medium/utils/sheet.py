import cv2,numpy as np,subprocess,sys
v=[]
for k in sys.argv[2:]:
    subprocess.run(f"ffmpeg -y -loglevel error -i /root/film/cache/seg/{k}.mp4 -vf select='not(mod(n\\,12))',scale=400:-1,tile=8x1 -frames:v 1 -update 1 /tmp/x.png",shell=True); v.append(cv2.imread('/tmp/x.png'))
cv2.imwrite(sys.argv[1],np.vstack(v))
