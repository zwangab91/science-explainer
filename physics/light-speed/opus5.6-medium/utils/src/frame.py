# python3 src/frame.py N [N ...]: draws single frames of the finished film (numbered from 0, title card included) as out/test/N.png
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from render import *
import card
os.makedirs(O+'test',exist_ok=True)
for n in map(int,sys.argv[1:]):
    cv2.imwrite(O+f'test/{n}.png',(card.fr(n/30) if n<108 else frame((n-108)/30))[...,::-1])
