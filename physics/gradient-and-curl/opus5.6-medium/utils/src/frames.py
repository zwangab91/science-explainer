"""Draws single film frames as PNG: python frames.py OUTDIR 100 2000 ..."""
import sys,os
from scenes import *
os.makedirs(sys.argv[1],exist_ok=True)
for i in map(int,sys.argv[2:]): Image.frombytes('RGB',(W,H),render(frame(i/30),i)).transpose(Image.FLIP_TOP_BOTTOM).save(f'{sys.argv[1]}/{i}.png')
