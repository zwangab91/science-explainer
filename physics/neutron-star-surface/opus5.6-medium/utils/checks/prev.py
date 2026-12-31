import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
import os;os.environ['Q']='.25'
from multiprocessing import Pool
import subprocess
def f(i):
    from film import frame;return frame(i/6).tobytes()
if __name__=='__main__':
    from tl import END
    p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 480x270 -r 6 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p preview.mp4'.split(),stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(f,range(int(END*6)),4):p.stdin.write(b)
    p.stdin.close();p.wait()
