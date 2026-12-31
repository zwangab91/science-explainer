"""Makes the four drifting-electron simulations cache/flow_*.npy once, before several workers need them."""
from eng import *;import film
for i in range(int(DUR*4)):
    if film.T3[0]<i/4<film.T3[1] or film.T5[0]<i/4<film.T5[1]: film.frame(i/4)
