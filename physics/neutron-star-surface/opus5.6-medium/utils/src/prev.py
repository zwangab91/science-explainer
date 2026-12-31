import os;os.environ['Q']='.25'
from multiprocessing import Pool
import subprocess
def f(i):
    from film import frame;return frame(i/6).tobytes()
if __name__=='__main__':
    from tl import END
    p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 480x270 -r 6 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p ../out/prev.mp4'.split(),stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(f,range(int(END*6)),4):p.stdin.write(b)
    p.stdin.close();p.wait()
