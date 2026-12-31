import sys,film;from eng import Image
for a in sys.argv[2:]: Image.fromarray(film.frame(float(a))).resize((960,540),1).save(f'pv/{sys.argv[1]}_{a}.png')
