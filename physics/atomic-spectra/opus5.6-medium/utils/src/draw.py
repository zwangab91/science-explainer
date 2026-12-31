# Draws single frames as PNG: python draw.py 90 1080 ...   writes test/<frame>.png
import sys,os
from film import *
os.makedirs('test',exist_ok=True)
for n in map(int,sys.argv[1:]): frame(n/30);Image.fromarray(read().copy()).save(f'test/{n}.png')
