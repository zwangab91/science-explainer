# How to rebuild "GPS and Einstein"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/` with three.js. A script opens the page in a
browser without a window, asks for frame 0, 1, 2 and so on, and saves each as a JPEG. ffmpeg joins them.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.
The satellites follow 32 real GPS orbits, and the errors shown for the blue dot are calculated from them in `src/phys/sim.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh                                   # pinned tools and downloads, each checked by SHA-256
    bash build.sh                                   # makes "GPS and Einstein.mp4" and "GPS and Einstein.srt"
    bash test.sh "/path/to/GPS and Einstein.mp4"    # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the satellites, records the narration again, rebuilds the sound and downloads the map tiles again.
Without it, the results stored in this package are used. `STEP=prepare`, `sound`, `render` or `encode` runs one step only.
Drawn frames are kept in `src/fr` (about 3209 MB), so a stopped run carries on where it was.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Prepare | copies the Earth pictures, map and simulation result | `web/tex/`, `web/wander.json` | 1 s |
| with REMAKE=1 | `phys/almanac.py`: reads the original orbit file | `phys/alm.csv`, `web/alm.json` | 5 s for these three |
| with REMAKE=1 | `phys/sim.py`: clock rates, position errors through a day | `phys/results.txt`, `phys/wander.json` | |
| with REMAKE=1 | `dem.py`: New York from public elevation tiles and city lights | `web/tex/ny.jpg` | |
| Sound, with REMAKE=1 | `tts.py`, then `audio.py`, then ffmpeg for gain and limiter | `out/vo.wav`, `web/timeline.json`, `out/mix.wav`, `out/master.wav` | 1.5 min |
| Captions | `srt.py` | `out/gps.srt` | under 1 s |
| Pictures | `web/render.mjs`, four at a time | `fr/000000.jpg` to `fr/007366.jpg` | 10 min |
| Encode | the last ffmpeg command | `../GPS and Einstein.mp4` | 4.5 min |

The code: `web/film.js` holds the scenes and their timing, `city.js` the night city, `phone.js` the phone, circuit board and 1977 console,
`util.js` the real orbits, Earth and satellite, `kit.js` small tools, `main.js` focus blur, glow, colour and lettering.
Each scene takes its start time from `web/timeline.json`, which the voice step writes.

The pictures are drawn in two pieces, frames 0 to 6774 and 6775 to 7366. The street scene leaves a trace of a few colour steps
on the closing city scene when the same browser draws both, and the film was made with that break.

## Random numbers

All are seeded, so nothing changes from run to run. In the pictures, `rng(n)` and `hash(n)` in `kit.js` are called with fixed numbers (stars, city, lights,
grain). `audio.py` uses numpy's generator with seed 1 and `dem.py` with seed 4. The voice gave the same result each time.

## Tested

In a new, empty folder with a space in its path, after `NO_APT=1 bash setup.sh`, on the same type of machine that made the film.

- The whole film was rebuilt, with `REMAKE=1` for the prepare, sound and render steps. **The picture stream and the sound stream are identical to the published film**
  (same SHA-256 of both streams: picture `ae4927ed...`, sound `12d1eee7...`; see them with `ffmpeg -i film.mp4 -map 0:v -map 0:a -c copy -f streamhash -`).
- That took two corrections to `build.sh`, both in this package: the break between the two pieces was first 14 frames too early (12 frames differed by up to 11 of 255
  colour steps), and the join cut off the last two black frames. The frames around the break and the encode step were then run again. The corrected script has not been
  run from start to finish in one go.
- All 7,367 frames are byte for byte the originals.
- With `REMAKE=1` the narration, its timings, the simulation, the map, the mix, the finished sound and the captions are byte for byte the originals.
  This covers all 28 narration lines.
- The compressed sound came out identical both ways: joined from `audio/final-mix.m4a`, and compressed again from the remade mix.

Six frames against the published mp4 with `test.sh` (the mp4 is compressed and the picture has fine grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 650 | 21.667 s | 0.988 | 47.7 dB |
| 1700 | 56.667 s | 0.968 | 40.8 dB |
| 3120 | 104.000 s | 0.986 | 47.7 dB |
| 4440 | 148.000 s | 0.982 | 44.1 dB |
| 5950 | 198.333 s | 0.984 | 46.5 dB |
| 7000 | 233.333 s | 0.982 | 45.6 dB |

Frame 1700, a city of thousands of tiny lights, is the lowest because compression costs it the most.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- Another build of ffmpeg compresses the sound slightly differently. That is why the published sound stream is included.
- The published file may carry extra provenance information added on upload, so compare the two streams, not the file checksum.
- The encoder is fixed at 6 threads, which is what it chose on the original machine. Another number changes the compressed file slightly.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.
- The elevation tiles come from a public server and could be updated one day. The finished map is included.

## Not yet tested

- The apt step of `setup.sh`, and the download of node, on an empty machine.
- Another type of processor.

## Checking the physics

`cd src/phys && python3 almanac.py check` compares the 256 orbit numbers with the original file. `sim.py` (use `venv/bin/python`) prints the figures quoted in the film
and stops if the sign of the orbit-shape effect is wrong.
