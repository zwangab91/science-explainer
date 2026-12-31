import OpenEXR,numpy as np
def rd(p):
    c=OpenEXR.File(p).channels()
    k='RGBA' if 'RGBA' in c else ('RGB' if 'RGB' in c else None)
    if k: return c[k].pixels[...,:3].astype(np.float32)
    return np.stack([c[x].pixels for x in 'RGB'],-1).astype(np.float32)

def rda(p):
    c=OpenEXR.File(p).channels()
    if 'RGBA' in c: return c['RGBA'].pixels.astype(np.float32)
    return np.stack([c[x].pixels for x in 'RGBA'],-1).astype(np.float32)
