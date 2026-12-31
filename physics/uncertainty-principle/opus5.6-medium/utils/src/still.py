# One film frame as PNG: python src/still.py FRAME out.png [FRAME out.png ...]
import sys;from eng import *;import film
from PIL import Image
for n,o_ in zip(sys.argv[1::2],sys.argv[2::2]): film.frame(int(n)/30);Image.fromarray(read()).save(o_)
