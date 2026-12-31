import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter
R=[]
for b in(0,3):
    R.append(np.hstack([np.kron((lambda J:J/J.max())(gaussian_filter(np.load(f'../data/im_{sys.argv[1]}_{c}.npy'),b)),np.ones((4,4))) for c in 'abcdefgh']))
Image.fromarray((np.vstack(R)*255).astype('u1')).save('/tmp/i.png')
