import sys,film;from PIL import Image
film.LOW='-l' in sys.argv
for a in sys.argv[1:]:
    if a[0]=='-':continue
    t=eval(a,{**vars(film),'D':film.DUR});Image.fromarray(film.frame(t)).resize((960,540)).save(f'out/s_{t:07.2f}.png')
