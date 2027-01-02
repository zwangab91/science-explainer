# Data behind the round-2 review (Fable, max effort)

All measured on frames of `twin-paradox-12m49s.mp4` extracted at 960 x 540 (so pixel figures are half the full-size ones).

- `trk_giant1.csv`, `trk_giant2.csv`: flash position per frame in the giant-clock scene (frames 3430 to 3800 and 4940 to 5060). Columns: frame, then x, y, brightness for the upright flash and, in the first file, for the slanted flash. Made by `track3.py`.
- `trk_race1.csv`, `trk_race2.csv`, `trk_race3.csv`: the three runs of the ball race (frames 7158 to 7500, 7512 to 7830, 7836 to 7990). Columns: frame, then x, y, score for the ship's flash, the ship's ball, Ben's flash, Ben's ball. Made by `track4.py` and `track5.py`.
- `hands.py`: clock-hand angles in the scene at 4:52 to 5:06.
- `pace_rows.json`: words, times and number words per script line (`pace2.py`); `segs2.py` groups them by scene.
- `voicestats_new.json`: pause and pitch statistics of the mixed sound track, made with `../../fable-max-data/run_voicestats.js` from round 1.
- `film_asr.json`: the speech recogniser's transcript of the finished film, sentence by sentence, beside the script (`asr2.py`, `asrcmp.py`).

The scripts read frames from a scratch folder (`/tmp/tp2/full/`), so they need the frames extracted again before they will run.
