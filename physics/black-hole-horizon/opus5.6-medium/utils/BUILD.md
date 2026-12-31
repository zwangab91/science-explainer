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
`versions.txt`, the picture pieces, the narration and the sound came out identical in our tests. `build.sh` recognises such a processor
and prints the checksums of the published film beside yours.
On other processors the ray tracer is compiled for that processor and rounds differently in the last digits. The eye cannot see it: pieces
compiled for a different Intel type matched the originals with SSIM 0.997 to 0.999. The compressed file, and so its checksum, then differs.
The copy of the mp4 you download may also carry a provenance tag that changes the file's checksum but not its picture or sound; the
checksums printed by build.sh ignore it.

## Tested

In new empty folders with different paths, on 4 cores:

- 8 two-second pieces from across the film were rendered again: those starting at
  0:02, 0:10, 0:30, 0:50, 1:16, 1:32, 2:04 and 3:20. All 8 are byte for byte the same as the pieces in the film.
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

- Narration: all 40 lines made again, every sample identical to the recordings.
- Sound: music and effects made again and mixed, every sample identical; the AAC file is identical too.
- All files in `assets/` made by prep.py, and the captions, are identical.
- One piece was also encoded with Ubuntu's own ffmpeg and x264 packages: identical.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The whole film was not rendered again from this package in one go. The 8 pieces above are 16 of its 249 seconds.
- setup.sh was tested on the machine that already had the Ubuntu packages and the voice model; the lines that install the packages with apt and
  download the models were not run on a bare machine. The addresses of the models were checked.
- Results on AMD or ARM processors were not tested. ARM is not supported by setup.sh.
