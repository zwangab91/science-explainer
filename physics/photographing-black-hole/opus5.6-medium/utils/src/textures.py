# Unpacks the two sky pictures into plain pixel files for the C++ renderer.
from PIL import Image
for a in('earth-blue-marble.jpg','night-sky.png'): open('cache/'+a[:-4]+'.rgb','wb').write(Image.open('cache/'+a).convert('RGB').tobytes())
