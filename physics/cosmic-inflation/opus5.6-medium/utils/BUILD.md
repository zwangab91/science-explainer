# Rebuild the film "Cosmic Inflation"

Length 3 min 54 s, 1920 x 1080, 24 frames a second. No video generation model is used. OpenGL shaders called from Python draw every frame, Blender's Cycles draws the photoreal pictures, numpy makes the music and sounds.

    tar xzf source.tar.gz && cd cosmic-inflation
    tar xf ../hall-pictures.tar -C ..      # optional: saves about 50 minutes of drawing
    bash setup.sh                    # installs the pinned tools
    bash build.sh                    # makes src/out/Cosmic Inflation.mp4

Times are for 4 cores of the processor named in `versions.txt`.

| Step | Command (all inside prepare.sh and build.sh) | Time | Writes |
|---|---|---|---|
| Numbers | `rigor/phys.py` (run with `REMAKE_NUMBERS=1`; needs CAMB) | 10 s | `tab.json`, and prints every number in the film (`rigor/results.txt`) |
| Noise, milk swirl | `pre.py` | 30 s | `a/noise.npy`, `a/milk.npy` |
| Coloured sky patches | `sky.py` | 20 s | `a/cell*.npy` |
| Stars and Milky Way glow | `milkyway.py` | 20 s | `a/stars.npy`, `a/mw*.npy` |
| Hand, teapot, cup of milk, orange, telescope | `pics.py unpack`, or Blender with `REMAKE_PICTURES=1` | 5 s, or 25 min | `a/*.npz`, `a/hand.npy` |
| Tea hall, 24 pictures along the camera path | `bl/hallanim.py`: pictures 0 to 3 with 16 samples, 4 to 23 with 9 | 50 min, or none with `hall-pictures.tar` | `a/hall_*.npz` |
| Narration | from `audio/vo.flac`, or `vo.py` with `REMAKE_VOICE=1` | 1 s, or 2 min | `audio/vo.wav`, `cues.json` |
| Music, sounds, mix | `audio.py` | 30 s | `audio/mix.wav` |
| Subtitles | `srt.py` | 1 s | `out/film.srt` |
| Frames | `seg.py`, 117 pieces of 48 frames, 4 at once | about 60 min | `seg/*.mp4` |
| Join and encode | ffmpeg, last lines of `build.sh` | 5 min | the film |

`film.py` holds the shaders and the camera work; `scenes.py` holds each scene, its cut time (`CUT`) and the cross-fades (`HARD`); `eng.py` is the drawing engine; `script.py` is the narration.

Random numbers: every generator has a fixed seed in the code (numpy `default_rng(n)`, Cycles seed 0).

What may differ: OpenGL runs on the processor (Mesa llvmpipe), so another Mesa version or processor can change the last digits of a colour. The same holds for Blender's denoiser. x264 with a bit-rate cap and several threads gives a slightly different file on each run. The picture does not change visibly.

`cube.py` shows how the six faces in `inputs/cmb` were cut from the original repository; the result is included, so it need not be run.

## Tested

The two archives were unpacked into a new folder with another path and a new Python environment on the same machine. After `setup.sh` and `prepare.sh`, all noise, sky, star, milk, hand, hall and Blender picture files, the distance table, the narration and the sound mix were identical to the ones used for the film. One narration sentence spoken again ("You wouldn't call that luck.") was identical to the recording. `bash test.sh "Cosmic Inflation.mp4"` drew 8 frames and compared them with the compressed film (film grain and compression limit the match to about 40 dB):

- 6.0 s: PSNR 39.6 dB
- 20.5 s: PSNR 41.4 dB
- 40.0 s: PSNR 41.1 dB
- 72.0 s: PSNR 40.0 dB
- 90.0 s: PSNR 41.5 dB
- 140.0 s: PSNR 38.8 dB
- 200.0 s: PSNR 41.3 dB
- 215.0 s: PSNR 41.2 dB

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The Blender pictures were not redrawn in full for this test, only started at small size to check that the scripts run. A redraw should look the same, but was not compared.
- The `pillow` version on the original machine was a local build (13.0.0.post1); the public 13.0.0 is pinned and gave matching frames.
This package makes the second cut, corrected after an independent fact-check: caption on 90 doublings, sky map the right way round, South Pole star field, and three labels.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- `build.sh` was not run from start to finish as one command. Its frame, join and encode commands are the ones that made the film.
