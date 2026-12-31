# How to rebuild "Divergence"

A film of 3 min 59 s, 1920 x 1080, 24 frames a second (5,744 frames). Everything runs on an ordinary processor; no graphics card, no paid service.
Times are for 4 cores (Intel Xeon at 2.6 GHz, 16 GB).

    bash setup.sh        # once, on a clean Ubuntu 24.04 with Python 3.13 (NO_APT=1, NO_VOICE=1 and ASR=1 are explained inside)
    bash build.sh        # everything, writes Divergence.mp4 in this folder
    bash test.sh Divergence.mp4      # draws ten frames again and compares them with a film file

The steps, each of which can be run alone with `bash build.sh <step>`:

| Step | What it does | Writes | Time |
|---|---|---|---|
| `voice` | Reads `script.py` aloud with the Kokoro voice, sentence by sentence, and notes when each starts. All shot timing follows from `cues.json`. In a full build the included recording is used; `bash build.sh voice` puts the included sentence clips together again; `REMAKE=1` speaks them again | `src/audio/vo.wav`, `src/cues.json`, `src/out/film.srt` | under 1 min; 3 min to speak again |
| `prepare` | Paints the pebble bed, moves 10,368 specks through the two pond shots, measures and rebuilds the messy flow, traces the magnet's lines, redraws the two panels from "Gradient and Curl" | `src/a/*.npz`, `src/a/pair/*.jpg` | about 2 min (the last three are included) |
| `check` | Divergence of the pond's flow, and the missing water in each half | printed figures | under 1 min |
| `sound` | Finds when each speck crosses a wall, then makes the music, effects and mix in time with the pictures | `src/times.json`, `src/audio/mix.wav` | 1 min |
| `render` | Draws all frames in pieces of 2 seconds. Finished pieces are skipped, so it can be stopped and restarted. Delete `src/seg/*.mp4` after any change | `src/seg/000.mp4` to `119.mp4` | about 80 min |
| `encode` | Joins the pieces, brings the sound to about -14.5 LUFS, encodes | the film | about 5 min |

`recorded/narration.flac` and `recorded/final-mix.flac` are the exact narration and sound used in the published film.

## Code map (`src/`)

- `script.py` words of the film and pauses; `vo.py` narration; `srt.py` captions; `asr.py` optional proofreading by speech recognition
- `field.py` the pond's water and the box counts; `sim.py`, `simh.py` the specks; `helm.py` the flow rebuilt from two maps; `magnet.py` the bar magnet
- `bed.py` the pond bed; `eng.py` drawing (water, caustics, shafts of light, plants, glow, text)
- `film.py` the 12 shots; `frame(t)` returns the picture at time t. `python3 still.py x 135` saves the frame at 135 s; `sheet.sh`, `contact.py` make small previews
- `film_t.py`, `audio.py` sound; `seg.py`, `rs.sh`, `final.sh` render and encode

## Random numbers

Every generator has a fixed seed written in the code: 31 (bed), 17 (swirls), 3 and 8 (specks, also as Sobol seeds), 1 and 7 (sound), 5, 6, 12 and 23 (`film.py`), and those in `pair/`.
Film grain depends only on the frame number.

## What can differ

- The narration can change by inaudible rounding on another processor, so the recording is used by default. If it is spoken again, sentence times could move by a few milliseconds.
- The specks' paths are long simulations. On another processor type, rounding could move single specks slightly, and a count on screen could change by one.
- Pictures drawn with another OpenGL driver or Mesa version differ by rounding at edges.
- The mp4 itself will not be byte-for-byte equal unless the ffmpeg and x264 builds are the same.

## Tested

The package was unpacked into an empty folder whose path contains a space, on the machine type listed in `versions.txt`.

- `prepare`: pebble bed and both speck simulations identical to the originals. `helm.py`, `magnet.py` and the two "Gradient and Curl" panels, remade: identical.
- `check`: missing water 0.0 L/s in the half without the drain, 5.0 L/s in the half with it.
- `voice`: one sentence spoken again from scratch: identical, sample for sample.
- `sound`: the mix is identical, sample for sample.
- `render`: one 2-second piece (3:40 to 3:42) drawn again: identical file. Ten single frames drawn again with `test.sh` and compared with the published mp4 (SSIM; the mp4 is compressed, so 1.0 is not expected; frames at 5 s and 80 s were also compared with the originals before compression and are identical):

| Time (s) | 5 | 36 | 62.5 | 80 | 98 | 124 | 160 | 210 | 221 | 229 |
|---|---|---|---|---|---|---|---|---|---|---|
| SSIM | 0.974 | 0.971 | 0.963 | 0.969 | 0.978 | 0.972 | 0.980 | 0.978 | 0.978 | 0.976 |

- `encode`, run on the original pieces of the first cut: picture and sound streams identical to that cut.

This package makes the second cut, in which the captions at 3:38 and 3:47 are larger and white. The `render` line and the table were tested on this cut. The other steps were tested on the first cut, and nothing they use has changed.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None.

## Not yet tested

- `setup.sh` was written from the installed packages but has not been run on a freshly installed machine.
- The whole film has not been drawn a second time from start to finish, and the whole narration has not been spoken again.
