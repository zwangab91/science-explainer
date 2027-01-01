# How to rebuild "The Standard Model"

No video generation model was used. Every picture is calculated by the Python code in `src/`, which draws with OpenGL shaders on the
ordinary processor (no graphics card needed). `film.py` holds the scenes and their timing. `table.py` and `table.glsl` trace the light
through the walnut case, the glass marbles, the brass and the apple. `space.py` and `space.glsl` do the same for marbles, bubbles and the balance in
empty space, and also draw nuclei, electron clouds, the Sun and hot gas. `eng.py` draws lines, dots, lettering and glow. Each picture is passed to ffmpeg.
The voice is the open Kokoro text-to-speech model reading the script in `vo.py`. The music and effects are calculated in `audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes standard-model.mp4 and standard-model.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film

`REMAKE=1 bash build.sh` also records the narration again, rebuilds the sound and packs the nuclei again. Without it, the recorded sound is used,
already compressed as in the published film. `STEP=data`, `STEP=sound`, `STEP=render` or `STEP=encode` runs one step only. A stopped render goes on
where it left off; delete `src/seg/` to draw again. Do not let two runs draw the same piece at once: they write the same temporary file.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| data | `tex.py` | `cache/wood.npy`, `top.npy`, `lid.npy` (walnut, velvet with brass name plates, lid with the title) | 9 s |
| data | copies `data/pack*.npy` | positions of the balls in a nucleus of 12, 56 or 197 and in the heap of 207 electrons | under 1 s |
| sound (REMAKE=1) | `vo.py`, one line that writes `land.json`, `audio.py`, then ffmpeg for gain and limiter | `audio/vo.wav`, `cues.json` (time of every sentence), `land.json` (moment each marble lands), `audio/mix.wav`, `audio/fin.wav` | 1.8 min |
| sound: captions | `srt.py` | `film.srt` | under 1 s |
| render | `seg.py`, four workers | `seg/000.mp4` to `seg/062.mp4`, 96 frames each (the last one 45) | about 41 min |
| encode | the last two ffmpeg commands | `cut.mp4`, `../standard-model.mp4` | about 5 min |

`sheet.py out.jpg 480 4 10 20 30 40` (run in `src/`) makes a contact sheet: width of each picture, columns, then times in seconds.
`contact-sheet.sh out.jpg 005 006` does the same from finished pieces, two pictures a second.

## Random numbers

With the one exception below, all were seeded from the start, so nothing changes from run to run. Pictures: numpy generators with fixed seeds in `tex.py` (4), `table.py` (3), `space.py` (2, 5, 9, and the
number after the ball count in `pk()`) and `film.py` (2, 3, 8, 12, 21 and the seeds given to each scene). The film grain depends on the frame number. Sound: seeds 8
and 5 (`audio.py`). The voice model gave the same result each time.

One choice was not seeded in the original film: the timing of each marble's tiny hop in the half second after the apple lands (about 214.4 to 214.9 s)
came from Python's `hash()`, which changes with every start. The 17 numbers were recovered from the film's own frames and are now written in `film.py` (`HOP`).
With them, piece 053 comes out byte for byte the original.

## Tested

In a new, empty folder with another path (with a space in it), after `NO_APT=1 bash setup.sh`, on the kind of machine that made the film.

- `bash build.sh`, every step, whole film: all 63 pieces, the joined picture file and the captions are byte for byte the originals, and the sound
  stream is identical to the published film (MD5 161e8b0f2d07f3d4ef239701278875ab). The final picture stream is not, because of the last encode (see
  "What can differ"). Against the published film it gives 47.8 dB PSNR on average and 44.0 dB in the worst frame.
- `REMAKE=1` for the sound step: the whole narration (every line), `cues.json`, `land.json`, the finished sound and the captions are identical. The four nuclei files and
  the three textures, calculated again, are identical too.
- `test.sh`: eight frames before compression against the published mp4, which is compressed, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 320 | 13.33 s | 0.973 | 43.7 dB |
| 620 | 25.83 s | 0.979 | 46.3 dB |
| 1120 | 46.67 s | 0.977 | 46.0 dB |
| 2230 | 92.92 s | 0.977 | 45.9 dB |
| 3130 | 130.42 s | 0.978 | 45.2 dB |
| 4400 | 183.33 s | 0.979 | 46.7 dB |
| 5000 | 208.33 s | 0.980 | 46.0 dB |
| 5760 | 240.00 s | 0.979 | 45.6 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. Every file used by the final cut is here or is fetched by `setup.sh`.

## What can differ

- The final encode has a bit-rate cap and uses several threads, so its file differs a little each time, even on the same machine with the same pieces.
  Compare the pieces in `src/seg/`, which are made with one thread, or the pictures. The sound stream comes out the same.
- The software renderer (Mesa llvmpipe) makes its code for the processor it runs on. Another processor or Mesa version may change the last
  digit of some pixels. The voice model may also differ in the last digit.
- The ffmpeg and x264 libraries used here were builds made for the working container. Ubuntu's own may compress the pieces slightly differently.
- `audio/mix.wav` holds the time it was written, so its checksum changes. The finished sound does not.
- The published file may carry extra provenance information added on upload, so compare streams, not the file checksum.

## Not yet tested

- The `apt-get` line of `setup.sh` and the download of the voice model: both were already on the test machine.
- Python 3.12, the default of Ubuntu 24.04. The film was made and rebuilt with Python 3.13.18.
- A build on another machine or type of processor.
- If Mesa crashes on your processor with "Illegal instruction", try `export GALLIUM_OVERRIDE_CPU_CAPS=avx` first. This film was made without it.

## Checking the physics

`venv/bin/python checks/check-numbers.py` recalculates the numbers in the film: the apple's recipe, muons through the apple, top quark against gold atom,
the electron's magnetism, the first step of fusion and the share of dark matter. `checks/find-glitches.py film.mp4` looks for single odd frames.
`sources-and-accuracy.md` lists the sources and simplifications.
