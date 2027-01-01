# How to rebuild "Why Is There Something?"

No video generation model was used. Every picture is made by the Python code in `src/`. `film.py` holds the scenes and their timing,
`core.py` the lit balls and the fog, and `eng.py` the camera, glow, lines and lettering. They draw with OpenGL on the processor, so no
graphics card is needed. The sand boxes, gold grains, brass balance, field of boxes and the woman beside the box of space are 77 still
pictures made in Blender by the scripts in `src/plates/`; `film.py` blends them and adds the moving grains, light and lettering.
The voice is the open Kokoro text-to-speech model reading `lines.py`. The music and effects are calculated in `audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh                                 # pinned tools and downloads, each file checked by SHA-256
    bash build.sh                                 # makes "Why Is There Something.mp4" and ".srt"
    bash test.sh "Why Is There Something.mp4"     # optional: draws eight frames and compares them with a finished film

- `REMAKE=1 bash build.sh` also records the voice and mixes the sound again. Without it, the saved sound is used, already compressed as in the published film.
- `BLENDER=1 bash setup.sh`, then `BLENDER=1 bash build.sh`, also draws the 77 Blender pictures again.
- `STEP=prepare`, `STEP=render` or `STEP=encode` runs one step only. `WORKERS=8` draws eight pieces at once (default 4).

## What each step does

Times are for 4 cores of an Intel Xeon at 2.3 GHz. Files are in `src/` unless another place is given.

| Step | Command inside build.sh | Writes | Time |
|---|---|---|---|
| Blender pictures (BLENDER=1) | `plates/render.sh`, then `plates/conv.py` | `plates/o/*.exr`, then `plates/np/*.npy` | 25 min |
| Saved Blender pictures (otherwise) | `plates/pack.py unpack` | `plates/np/*.npy` | a few seconds |
| Two borrowed shots | two ffmpeg commands | `clips/earth/*.jpg`, `clips/tank/*.jpg` | under 1 min |
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | with the next row, about 1 min |
| Music and mix (REMAKE=1) | `audio.py` | `audio/mix.wav` | |
| Captions | `srt.py` | `Why Is There Something.srt` | under 1 s |
| Pictures | `seg.py 0` to `seg.py 30` | `seg/000.mp4` to `030.mp4`, 240 frames each (the last one 50) | 8.5 min |
| Join and encode | the last ffmpeg commands | `v.mp4`, then the finished film | 4.5 min |

The Blender pictures are kept as 16-bit floating-point numbers, because the film brightens and mixes them before turning them into
screen colours. The `.mkv` files hold those numbers without any loss, but they are not meant to be watched.

The Earth in a stream of neutrinos (3:11 to 3:18) and the Super-Kamiokande tank (3:29 to 3:37) are shots from another film of this series,
"What If You Were a Neutrino?". The two pieces are included here. That film's own rebuild package makes them from code.

## Random numbers

All are seeded, so nothing changes from run to run. `film.py` uses numpy generators with fixed seeds, `audio.py` seed 8, and Blender its fixed
default seed. The tally of decays (2:47 to 2:56) is 80,000 random draws with the measured 2.45% difference, seed 7. The seed was chosen among
the first eight so that the draw ends on the measured 51.2 to 48.8, not on a chance deviation. The voice gave the same result each time.

## Tested

On 31 December 2026, in a new folder with another path (with a space in it), after `setup.sh` with `NO_APT=1`, on the same machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 420 | 14.0 s | 0.974 | 43.6 dB |
| 830 | 27.7 s | 0.982 | 46.7 dB |
| 1700 | 56.7 s | 0.979 | 45.0 dB |
| 2475 | 82.5 s | 0.978 | 45.7 dB |
| 4350 | 145.0 s | 0.981 | 46.2 dB |
| 5670 | 189.0 s | 0.977 | 42.9 dB |
| 6180 | 206.0 s | 0.980 | 45.3 dB |
| 7030 | 234.3 s | 0.980 | 46.4 dB |

- The whole film was drawn again from this package: all 31 pieces (7,250 frames) are byte for byte the originals.
- `REMAKE=1`: the whole narration, the sentence times, the captions and the sound mix are identical to the original, sample for sample.
- The pictures of the two borrowed shots are byte for byte the original, and the unpacked Blender pictures hold exactly the original numbers.
- `STEP=encode`: the sound stream is identical to the published film. The picture stream is not bit for bit the same, for the reason given
  under "What can differ" (56 dB against the published film over the first 40 seconds, which nobody can see).
- `BLENDER=1`: all 77 Blender pictures were drawn again with the pinned Blender. None is bit for bit the same, but once turned into screen colours no value
  differs by more than 7 out of 255, and every picture matches at 73 dB or better. The film was not drawn again from these new pictures.
- The AAC sound made afresh from the mix is identical to the published one.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing. All code, data and settings used for the final cut are here.

## What can differ

- The final encode has a bit-rate cap and uses several threads. x264 then makes slightly different choices in each run, so the finished file never
  has the same checksum twice. The pieces in `seg/`, which it is made from, do.
- The Blender pictures, if drawn again, differ by an invisible amount (see above). The original ones are included and used by default.
- The drawing uses Mesa's software renderer (llvmpipe), version 25.2.8 from Ubuntu 24.04's updates. A later Mesa, or another type of processor,
  may change a pixel value in the last digit.
- The film was made with Python 3.13.18. `setup.sh` uses your Python if it is 3.13, and otherwise fetches 3.13.14.
- The voice model and the number libraries can also round differently on another processor.
- With `REMAKE=1` the sound is compressed again, and Ubuntu's own ffmpeg may write slightly different AAC bytes.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

## Not yet tested

- The apt step of `setup.sh`, the path that fetches Python 3.13.14, and a fresh download of the voice model (the files with the listed checksums were already there).
- The whole package on another machine or type of processor.

## Checking the physics

- `venv/bin/python checks/check-numbers.py` works out the four extra quarks in a billion, the light and matter in a 1.6 m box, and the size of a billion grains of sand.
- `venv/bin/python checks/check-neutrinos.py` works out the 7 in 100 against 3 in 100 for neutrinos and antineutrinos.
- `checks/check-voice.py` lets an open speech recogniser listen to the narration (how to install it is written in the file).
- `venv/bin/python checks/check-flicker.py src/seg/*.mp4` lists the frames that change most suddenly in each piece.
- `checks/sources-and-accuracy.md` lists the sources and the simplifications.
