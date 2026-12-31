"""Draws single frames of the film and saves them as PNG: testframes.py out_folder frame frame ..."""
import sys,os
from eng import *;import film
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for n in map(int,sys.argv[2:]): film.frame(n/30);Image.fromarray(read()).save(f'{o}/{n}.png')
