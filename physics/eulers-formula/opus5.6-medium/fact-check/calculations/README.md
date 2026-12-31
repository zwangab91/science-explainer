# Check scripts: Euler's Formula

Run from this folder. `numbers.py` needs only Python 3; the other two need numpy, and `measure_frame.py` also needs Pillow.

| File | What it checks | Command | Result |
|---|---|---|---|
| `numbers.py` | Takes the film's walks in 200,000 tiny steps using only its own rule (velocity = instruction times position), and compares e, e squared, minus one after pi beats, the 10, 100 and 1,000 straight pieces, the two turns, the spiral and 18 labels read from the film | `python3 -I numbers.py` | All match |
| `packet.py` | The electron wave at 3:28, recalculated by a different method | `python3 -I packet.py` | Matches to 14 digits |
| `measure_frame.py` | Measures the red and yellow paths in the picture itself | `ffmpeg -ss 133.8 -i "Euler's Formula.mp4" -frames:v 1 frame.png`, then `python3 -I measure_frame.py frame.png` | 1.62 and 1.06, against 1.60 and 1.05 exact; the lines are a few pixels wide |
| `results.txt` | Output of the three scripts | | |
