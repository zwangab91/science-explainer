# Where the light of a Sun-like star dead ahead peaks (500 nm at rest), by speed.
# Run: python3 spectrum_strip.py
import math
for b in (.27,.5,.9,.99,.991,.993,.995,.996,.997,.998,.999,.9992):
    g=1/math.sqrt(1-b*b); D=g*(1+b); print(b, round(g,2), 'peak500->%.1f nm'%(500/D))
