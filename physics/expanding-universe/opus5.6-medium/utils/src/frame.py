# python3 frame.py N out.png : draws film frame N at full size, exactly as in the film
import sys
from eng import *;import film
film.frame(int(sys.argv[1])/30);Image.fromarray(read()).save(sys.argv[2])
