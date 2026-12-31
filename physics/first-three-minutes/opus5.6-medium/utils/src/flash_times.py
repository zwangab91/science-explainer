# Writes the times of the antimatter flashes, which film.py picks, to film_times.py, where audio.py reads them.
import film
open('film_times.py','w').write('Td='+repr([float(x) for x in film.Td]))
