# frames.py N ... : draws single film frames at full size into out/test
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.path.insert(0,'src'); import comp; from PIL import Image
for n in sys.argv[1:]: Image.fromarray(comp.frame(int(n)/24)).save(f'out/test/{n}.png')
