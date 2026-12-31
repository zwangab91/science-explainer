# Fact-check calculations: Dark Matter
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy and scipy. `result.txt` holds the full output. The scripts are as used for the report; only file paths were turned into arguments, and two time steps with no data were dropped from `dm1.py`.
- `dm1.py`: NGC 3198 speeds, planet speeds, dark matter inside the Earth, and which simulated stars start faster than escape speed for three star masses. Run `python3 dm1.py PATH/ngc3198.csv PATH/cache` (both from the film's source and simulation files). Result: 5.3 times as much pull needed at the edge (4.5 with heavier stars); 26% of the stars and gas unbound at once; 0.58 to 0.77 kg.
- `dm2.py`: where mass, gas and X-ray light peak in the simulated cluster crash. Run `python3 dm2.py PATH/clshot.json PATH/cache`. Result: gap between mass and X-ray peak 48 kpc on the left, 192 kpc on the right; the left circle holds 29% of all X-ray light.
- `offsets.py`: the same gaps in the real Bullet Cluster, from published positions. Run `python3 offsets.py`. Result: 245 kpc for the larger cluster, 162 kpc for the smaller.

The stored galaxy runs hold data up to 352 million years. Later time steps in those files are all zeros. The film uses at most 312.
