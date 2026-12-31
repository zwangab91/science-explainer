# turns the five Blender pictures of the van (half-float EXR) into arrays for the renderer, bottom row first, values unchanged
import OpenEXR,numpy as np
for n in 'wide_base wide_red wide_green close_base close_red'.split():
    a=OpenEXR.File(f'../../plates/van_{n}.exr').channels()['RGBA'].pixels;assert a.dtype==np.float16;np.save(f'cache/van_{n}.npy',a[::-1])
