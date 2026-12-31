# Fact-check calculations: chaos
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy (run with Python 3.13, numpy 2.5) and g++ for two of them. PATH is the film's unpacked source folder, the one that holds `src/film` and `src/wx`.

- `pendulum.cpp`: when the four pendulum pairs part, by a different method and with 33-digit numbers. Run `g++ -O3 -march=native -o pendulum pendulum.cpp -lquadmath && ./pendulum` (about 25 seconds). Result: 3.97, 7.29, 11.03 and 14.17 s; 0.93 s gained per factor of ten. Output in `pendulum-result.txt`.
- `film_step_size.py`: the film's own pendulum code with finer steps. Run `python3 film_step_size.py PATH`. Result: the proton pair parts at 14.47 s with the film's steps and 14.17 to 14.18 s with finer ones. Output in `film_step_size-result.txt`.
- `recalculation.py`: the ordinary pendulum, sizes, the Lorenz table and the twin weather runs. Run `python3 recalculation.py PATH`. Result: two table rows printed without a zero (-10.297 and -10.715); the twins differ by 5, 32 and 74% on days 5, 12 and 19. Output in `recalculation-result.txt`.
- `crowd_shape.py`: the crowd's settled shape worked out from energy alone. Run `python3 crowd_shape.py PATH`. Result: within 3 pendulums in 1,000 of the film's curve. Output in `crowd_shape-result.txt`.
- `eclipse_path.py`: the film's shadow path against the published one. Run `python3 eclipse_path.py PATH`. Result: within 1 km. Output in `eclipse_path-result.txt`.
- `weather_maps.py`: how much two leading weather analyses differ. Needs xarray, zarr, fsspec and aiohttp, and reads public data over the network. Run `python3 weather_maps.py`. Result: 0.19 to 0.46 °C. Output in `weather_maps-result.txt`.

As first run, except `film_step_size.py`, which was tidied into one file and run again.
