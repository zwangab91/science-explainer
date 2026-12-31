# How to rebuild "Least Action"

No video generation model was used. Every picture is calculated by the Python code in `src/`. Three still backgrounds (the pond, the fish,
and the lamp with its mirror) are drawn once in Blender; light rays, water, waves, people, arrows, CD colours, dots and lettering are
drawn over them frame by frame. The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects
are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes least-action.mp4 and captions.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also draws the three backgrounds again, records the narration again and rebuilds the sound. Without it, the
finished backgrounds in `plates/` and the published sound in `audio/` are used. `STEP=plates`, `voice`, `sound`, `captions`, `render`,
`encode` or `check` runs one step only. `WORKERS=8` draws eight frames at once if the machine has eight cores.
If the drawing is stopped, run it again: finished pieces are kept.

`NO_APT=1`, `NO_VOICE=1` and `NO_BLENDER=1` make `setup.sh` leave out the system packages, the voice model and Blender. The last two are
needed only for `REMAKE=1`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz, without a graphics card.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Check the physics | `phys.py` | prints the results | a few seconds |
| Backgrounds (REMAKE=1) | `bpond.py fish`, `bpond.py pond`, `bpond.py mirror` | `plates/*.exr` | about 4 to 5 min |
| Voice | `lines.py`, or with REMAKE=1 `tts.py af_heart 0.95` | `work/vo/*.wav`; the second also `src/tl.json` (start and end of every line) | seconds, or about 1 min |
| Sound (REMAKE=1) | `audio.py`, then ffmpeg for loudness | `work/mix.wav`, `work/norm.wav` | about 1 min |
| Captions | `srt.py` | `captions.srt` | under 1 s |
| Pictures | `rend.py`, four at a time | 117 pieces of 48 frames, `work/seg/*.mp4` | 17 to 20 min |
| Join and encode | the last ffmpeg command | `least-action.mp4` | about 2 min |

## What the code files hold

- `phys.py`: the physics of the film (bending of light, the lifeguard's route, the ball's action, the turning arrows, the mirror) with its own checks.
- `eng.py`, `lib.py`: the drawing tools (glow, lines, arrows, lettering, colour of the finished picture).
- `s_pond.py`, `s_mid.py`, `s_end.py`: the scenes. `film.py`: the order of the scenes and `frame(t)`, which gives the picture at any time.
- `rend.py`, `testframes.py`, `lines.py`, `paths.py`: helpers for drawing, testing, and finding files.

One line in `s_end.py` keeps a detail of the published cut: the label "wavelength greatly enlarged" leaves at 160.0 s with a hard cut,
because the piece after it was not drawn again when the label was added.

## Random numbers

All are seeded, so nothing changes from run to run: Blender scene layout 4; film grain 100 to 105; `eng.py` and `lib.py` textures by the number
passed in; `s_pond.py` 12; `s_mid.py` 3, 6, 8 and 9; `s_end.py` 77 (the 5,200 dots), 8 and 5; `audio.py` 1 (effects) and one number per echo; `phys.py` 0.

## Tested

**On an empty Ubuntu 24.04 system** (full `setup.sh`, then `REMAKE=1 bash build.sh`, 27 minutes on 4 cores): the sound mix is identical to the original. Against the published mp4, 2,951 of 5,572 finished frames are identical pixel for pixel, and the others have a PSNR of 41.4 dB or more.

**On the machine that made the film:**

The archive was unpacked into a new folder with another path (and a space in its name), on the machine that made the film. `setup.sh` was run with `NO_APT=1`
and fetched its own Python 3.13.18 and packages. Then the whole film was built.

- Pictures: all 5,572 frames were drawn again. All 117 pieces are byte for byte the originals.
- `bash build.sh` to the end: the sound stream is identical to the published film. The picture stream was compressed again with the original command, so its
  bytes differ (see "What can differ"); 3,574 of the 5,572 finished frames are still identical pixel for pixel,
  and the others differ only as two compressions of the same picture do (PSNR 42.6 dB or more).
- `REMAKE=1`, voice: all 35 lines and the line times are byte for byte the originals.
- `REMAKE=1`, sound: the mix and the finished sound are byte for byte the originals, and so is the compressed sound stream.
- `REMAKE=1`, backgrounds: pond and fish have exactly the original pixel values. The lamp and mirror differ by faint render noise (see "What can differ").
- Captions: byte for byte the original.
- `STEP=check`: the printed results agree with the expected ones (for example a sine ratio of 1.333 for water, and 0.3306 for the sum of arrows by both methods).

Six freshly drawn frames against the published mp4 (`bash test.sh`). The mp4 is compressed and the film has fine grain, so 1.0 is not expected:

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 60 | 2.500 s | 0.974 | 44.2 dB |
| 1080 | 45.000 s | 0.977 | 44.1 dB |
| 1900 | 79.167 s | 0.971 | 44.3 dB |
| 3000 | 125.000 s | 0.970 | 44.3 dB |
| 4560 | 190.000 s | 0.967 | 41.1 dB |
| 5300 | 220.833 s | 0.971 | 44.0 dB |

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. Every file the final cut uses is here or is fetched by `setup.sh`.

## What can differ

- The finished file's picture stream is not the same byte for byte in every run, because x264 with a bit-rate cap and several threads does not repeat exactly.
  Its input, the 117 pieces, does repeat.
- The number crunching (numba with "fastmath") is compiled for the processor it runs on. Another processor may round the last digit differently, which can change
  a few pixels by one step out of 255.
- Blender gives slightly different render noise in `mirror.exr` each time. In a film frame drawn with a remade one (frame 3700), 7% of the pixels changed, nearly all by one
  or two steps out of 255 and none by more than 4. The original is included and used unless `REMAKE=1` is set.
- `pond.exr` here leaves out one layer of the Blender file (the picture before noise removal), which the film does not use.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.
- The film's pictures were turned into video colours with ffmpeg's default (BT.601) while the file is labelled BT.709. This shifts saturated colours a little against
  the raw drawings. It is kept, because it is how the published film looks. `test.sh` uses the same conversion.
- With REMAKE=1 the sound is compressed again. Ubuntu's own ffmpeg may give slightly different bytes than the one used here.

## Not yet tested

- Another type of processor.
