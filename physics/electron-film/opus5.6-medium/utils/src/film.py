from scenes2 import *
END=226.0
def scene(t):
    if t<19.6: return A(t)
    if t<23.1: return B0(t)
    if t<59.3: return B(t)
    if t<98.6: return C(t)
    if t<134.3: return D(t)
    if t<173.5: return Ex(t)
    if t<203: return Fx(t)
    return G(t)
def frame(t):
    im,ov=scene(t); o=finish(im,int(t*24)+7)
    if ov: ov(o)
    return o
