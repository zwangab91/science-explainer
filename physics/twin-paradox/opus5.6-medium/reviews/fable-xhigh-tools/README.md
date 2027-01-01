# Tools used for the Fable xhigh review of the twin paradox film

Written for one review, so paths are fixed: each script expects the film at `WORK_FOLDER/film.mp4`
and the subtitles at `film.srt` in the working folder. Change the path at the top of a script before use.
Needs ffmpeg, Python 3 with numpy, Pillow and soundfile, and node.

| File | What it does |
|---|---|
| `sheets_all.py` | Contact sheets of consecutive frames, none skipped. `python3 sheets_all.py 0 737 5 6 400 all` gives one sheet per second (30 frames, each 400×225, frame number and time above each). |
| `framediff.py` | Compares every frame with the one before it (mean brightness, mean change, largest local change). A single frame whose brightness jumps and returns is a flash. |
| `grab.sh` | Full-size frame at given times in seconds: `bash grab.sh 700.4 725.5`. |
| `track_flash.py` | Follows the brightest moving point through consecutive frames and prints its speed. Used to compare the two light flashes at 1:22 to 1:29. |
| `pace.py` | Pause list and a words-a-minute table by segment, from the clean narration (digital silence between clips) and the subtitle file. Edit the segment list `secs` for a new cut. |
| `feat.js`, `feat_node.js` | Voice analyzer, step 1: loudness and pitch every 10 ms. `ffmpeg -i narration.flac -ac 1 -ar 24000 -f f32le narr.raw` then `node feat_node.js narr.raw 24000 feat_narr.json`. |
| `feat2.js`, `feat2_node.js` | Voice analyzer, step 2: phrase statistics. `node feat2_node.js feat_narr.frames.json`. |

## Reading the voice analyzer's output

| Field | Kokoro narration of the 12:17 cut | Reference (3Blue1Brown, human) |
|---|---|---|
| `phrase_dur_mean` (s) | 1.5 to 1.6 | 2.9 |
| `phrase_dur_cv` | 0.39 to 0.40 | 0.72 |
| `phrase_median_sd_st` (semitones) | 1.22 | 2.28 |
| `frac_falling_gt2st` | 0.77 | 0.55 |
| `frac_rising_gt2st` | 0.03 | 0.10 |
| `contour_mean_pairwise_corr` | 0.35 | 0.11 |
| `contour_var_explained_by_mean` | 0.32 | 0.12 |
| pitch range, 5th to 95th percentile (semitones) | 10.4 | 15.2 |
| pauses a minute / median pause (s) / share silent | 29 / 0.45 / 24 to 27% | 18.5 / 0.31 / 11% |
| words a minute, overall | 163 | 196 |

The reference was measured by running the same two `.js` files inside the browser page that played the video
(audio tapped with the Web Audio API, whole video at normal speed). The analyzer needs a clean voice track:
music fills the pauses of a finished mix and hides them.
