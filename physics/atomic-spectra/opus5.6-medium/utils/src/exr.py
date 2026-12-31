import OpenEXR,numpy as np
def load(f):
    c=OpenEXR.File(f).channels();a=c.get('RGB') or c.get('RGBA');return np.asarray(a.pixels[...,:3],'f4') if a else np.stack([c[k].pixels for k in 'RGB'],-1).astype('f4')
