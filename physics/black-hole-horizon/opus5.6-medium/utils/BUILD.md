# How "Falling Into a Black Hole" is made

No video generation model is involved. Every frame is calculated by the code in `src/`: a C program follows light rays around
the black hole using Einstein's equations, and Python places the camera, draws the diagrams and text, and makes the sound.

## Make it

On Ubuntu 24.04, x86_64:

    bash setup.sh
    bash build.sh

The result is `out/falling-into-a-black-hole.mp4` (2560x1440, 24 frames per second, 4 min 9 s) and `out/captions.srt`.
The render can be stopped; running `build.sh` again continues where it stopped.

To speak the narration and make the music again as well: `VOICE=1 bash setup.sh`, then `REMAKE=1 bash build.sh`.
`REMAKE=sound bash build.sh` keeps the recorded narration and makes only the music, effects and mix again.

## Steps

Times are for 4 cores.

| Step | Code | What it does and writes | Time |
|---|---|---|---|
| 1 | src/bh.c, src/post.c | compiles the ray tracer and the camera finish (glow, exposure, grain) | 1 s |
| 2 | src/prep.py | turns the star catalogue, Milky Way picture, gas texture and temperature colours into `assets/` | 10 s |
| 3 | src/script.py, src/tts.py | narration text and voice (Kokoro, voice af_heart, speed 0.97), to `out/voice/`. The recordings are used unless REMAKE=1 | 1 s, or 42 s remade |
| 4 | src/audio.py, src/mix.py, src/srt.py | music and effects made from formulas, mix with the voice, captions, AAC sound | 2 s, or 50 s remade |
| 5 | src/seg.py, src/film.py, src/eng.py, src/tl.py, src/phys.py | renders 5976 frames as 125 two-second pieces in `out/seg/`. First run also makes `assets/fr2.pkl`, the table of what the distant friend sees | about 40 min |
| 6 | ffmpeg | joins the pieces and the sound, without compressing again | seconds |

`src/tl.py` works out the timing of every scene from the lengths of the narration files, so changing a line moves the picture with it.
`src/film.py` holds all scenes; `frame_at(t)` returns the picture at t seconds.

Extra tools, not needed for the film: `src/sheet.py` (contact sheet: `venv/bin/python src/sheet.py out/sheet.jpg 3 60 140`),
`src/verify.py` (checks the ray tracer against a second method with different equations), `src/asr.py` (speech recognition check of the
narration, after `CHECK=1 bash setup.sh`), `src/compare.py` (compares single frames with an mp4).

## Random numbers

All have fixed seeds: gas texture 4 (prep.py), music and noise 5 (audio.py), river particles 2 and background grain 0 (film.py), film grain
from the frame number (film.py, post.c), test rays 1 unless given (verify.py).

## What comes out identical

On an Intel processor of the Sapphire Rapids kind, or one with the same instructions (AVX-512 FP16, AVX-VNNI, AMX), with the versions in
`versions.txt`, the picture, the narration and the sound mix came out identical in our tests. `build.sh` recognises such a processor
and prints the checksums of the published film beside yours.
On other processors the ray tracer is compiled for that processor and rounds differently in the last digits. The eye cannot see it: pieces
compiled for a different Intel type matched the originals with SSIM 0.997 to 0.999. The compressed file, and so its checksum, then differs.
The copy of the mp4 you download may also carry a provenance tag that changes the file's checksum but not its picture or sound; the
checksums printed by build.sh ignore it.

## Tested

**The whole film, on an empty Ubuntu 24.04 system** (31 December 2026, 4 cores, an Intel processor of the kind named above). It had no compiler, ffmpeg,
Python or voice model. `VOICE=1 bash setup.sh` installed everything in 39 seconds, and `REMAKE=1 bash build.sh` then made the film again from
nothing in 37 minutes:

- Picture: all 5,976 frames, and the compressed video stream, are identical to the published film, bit for bit.
- Narration: all 40 lines spoken again are identical to the recordings.
- Music, effects and mix: every sample is identical.
- The one difference is the last step, which compresses the finished mix to AAC. The published film used a slightly different build of the same ffmpeg version.
  The two versions differ by a signal about 45 dB quieter than the sound. The published AAC is therefore in `recorded/mix.m4a`, and a normal `bash build.sh` uses it.
  Run that way on the same empty system, reusing the pieces it had just drawn, it gave a film whose picture and sound are both identical to the published one.

Smaller tests, in new empty folders with different paths:

- 8 two-second pieces: all byte for byte the same.
- Single frames compared with the published, compressed mp4 (the difference is the compression of stars and grain, since the pieces are identical):

  | Time | SSIM | PSNR |
  |---|---|---|
  | 0:03 | 0.941 | 42.2 dB |
  | 0:31 | 0.959 | 43.8 dB |
  | 1:00 | 0.978 | 46.1 dB |
  | 1:32 | 0.917 | 44.2 dB |
  | 2:20 | 0.983 | 41.0 dB |
  | 3:20 | 0.943 | 42.6 dB |
  | 4:00 | 0.980 | 40.2 dB |

- One piece was also encoded with Ubuntu's own ffmpeg and x264 packages: identical.

## Not yet tested

- AMD and ARM processors. ARM is not supported by setup.sh.
