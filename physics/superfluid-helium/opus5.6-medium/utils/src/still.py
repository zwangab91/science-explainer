import sys,film,time
from PIL import Image
film.LOW='-l' in sys.argv
for a in sys.argv[1:]:
    if a in('-l','x'):continue
    t=float(a);t0=time.time()
    try: Image.fromarray(film.frame(t)).save('out/st_%06.2f.jpg'%t,quality=90);print(a,round(time.time()-t0,1))
    except Exception as e:
        import traceback;traceback.print_exc()
