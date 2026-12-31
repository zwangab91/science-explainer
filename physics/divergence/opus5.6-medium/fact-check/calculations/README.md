# Fact-check calculations: Divergence
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy.

- `recalculation.py`: the pond's flow through every box, the balloon, the spring, the charges, the magnet, and the flow rebuilt from its two maps. The boxes, the magnet and the rebuild use other methods than the film does. Run `python3 -I recalculation.py PATH`, where PATH is the film's `src` folder (about two and a half minutes). Result: everything on screen agrees. Output in `recalculation-result.txt`.
