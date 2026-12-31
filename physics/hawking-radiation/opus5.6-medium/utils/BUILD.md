# How "Hawking Radiation" is made

No video generation model is involved. Every frame is calculated by the code in `src/`: a C++ program draws the lake and the water pouring into
the hole, a C program follows light rays around a black hole using Einstein's equations, and Python sets the timing, the camera, the
waves and the text, and makes the sound. The voice is the open Kokoro text-to-speech model reading `src/script.py`.

## Make it

On Ubuntu 24.04, x86_64:

    bash setup.sh
    bash build.sh

The result is `out/hawking-radiation.mp4` (1920x1080, 24 frames per second, 4 min 37 s) and `out/captions.srt`.
The render can be stopped; running `build.sh` again continues where it stopped.

To speak the narration and make the music again as well: `VOICE=1 bash setup.sh`, then `REMAKE=1 bash build.sh`.
`REMAKE=sound bash build.sh` keeps the recorded narration and makes only the music, effects and mix again.
`bash test.sh film.mp4` draws eight frames and compares them with a finished film. `PIECES="0 58" bash build.sh` draws only those two-second pieces.

## Steps

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Code | What it does and writes | Time |
|---|---|---|---|
| 1 | src/lake.cpp, src/lake_first.cpp, src/bh.c, src/post.c | compiles the water, the black hole ray tracer and the camera finish (glow, exposure, grain) | 2 s |
| 2 | src/prep.py, src/cube.py, src/prep2.py, src/lake.py | turns the star catalogue, Milky Way, Planck map, foam pattern and temperature colours into `assets/` | 17 s |
| 3 | src/script.py, src/tts.py | narration (Kokoro, voice af_heart, speed 0.98), to `out/voice/`. The recordings are used unless REMAKE=1 | 2 s, or 53 s remade |
| 4 | src/audio.py, src/synth.py, src/srt.py | music and effects made from formulas, mix with the voice, captions, AAC sound | 1 s, or 1 min remade |
| 5 | src/seg.py, src/film.py, src/lake.py, src/eng.py, src/tl.py | renders 6645 frames as 139 two-second pieces in `out/seg/` | about 1 hour |
| 6 | ffmpeg | joins the pieces and the sound, without compressing again | seconds |

`src/tl.py` works out the timing of every scene from the lengths of the narration files, so changing a line moves the picture with it.
A few moments in `src/film.py` were set by hand in seconds. `frame_at(t)` in that file returns the picture at t seconds.

Not needed for the film: `src/phys.py` (the physics calculations: how strongly each frequency escapes, temperatures, lifetimes; run
`venv/bin/python src/phys.py` after step 2), `src/asr.py` (speech recognition check of the narration, after `CHECK=1 bash setup.sh`), `src/compare.py`.

## Two versions of the water code

During the final render the reflections of stars on the lake looked blocky. `src/lake.cpp` is the corrected version and draws every lake scene.
One two-second piece, number 58, had been drawn before the correction and was kept. Its first few frames still fade out of the lake,
so `build.sh` draws that one piece with the first version, `src/lake_first.cpp`. The difference is invisible, but this gives the exact film.

## Random numbers

All have fixed seeds: gas texture 4 (prep.py), foam 3 and small ripples 11 (lake.py), music and noise 5 (synth.py), film grain from the
frame number (film.py, post.c); any other generator in film.py also has a fixed seed.

## What can differ

- On an Intel server processor with the Ice Lake instructions (also Sapphire Rapids and Emerald Rapids), with the versions in `versions.txt`, everything
  tested came out identical. `build.sh` recognises such a processor and prints the checksums of the published film beside yours.
  On other processors the code is compiled for that processor and rounds differently in the last digits, so the checksums differ.
- With REMAKE=1, a different build of the same ffmpeg version can compress the finished mix to slightly different bytes. The published
  compressed sound is therefore in `recorded/mix.m4a`, and a normal build uses it.
- The copy of the mp4 you download may carry a provenance tag that changes the file's checksum but not its picture or sound. The checksums printed by build.sh ignore it.

## Tested

In a new, empty folder with a space in its path, after `NO_APT=1 VOICE=1 bash setup.sh`, on the kind of machine that made the film:

- 24 of the 139 pieces (1,125 frames, from every part of the film) were drawn again: all byte for byte the original files. Pieces 0 to 10, 26, 48, 58 to 63, 97, 108, 114, 123 and 138.
- All files made in step 2 used by the pictures, and the captions: identical.
- Narration: every line spoken again is identical to the recording. The mix is identical, and so is its compressed sound.
- Step 6, given the drawn pieces and the original files for the rest: picture and sound identical to the published film (same checksums).
- Eight single frames against the published, compressed mp4. The low SSIM values are nearly black scenes, where compression removes film grain and
  faint stars. The pieces holding the frames at 0:06 and 1:57 were redrawn and are byte for byte the originals.

  | Time | SSIM | PSNR |
  |---|---|---|
  | 0:06 | 0.871 | 43.7 dB |
  | 0:27 | 0.986 | 43.9 dB |
  | 0:45 | 0.972 | 39.8 dB |
  | 1:24 | 0.973 | 40.7 dB |
  | 1:57 | 0.876 | 47.8 dB |
  | 3:00 | 0.877 | 48.5 dB |
  | 3:32 | 0.981 | 42.8 dB |
  | 4:22 | 0.971 | 40.4 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every script, input and recording used by the final cut is here or is fetched by setup.sh.

## Not yet tested

- Drawing all 139 pieces in one run, the apt step of setup.sh, `CHECK=1`, and AMD processors. ARM is not supported by setup.sh.
