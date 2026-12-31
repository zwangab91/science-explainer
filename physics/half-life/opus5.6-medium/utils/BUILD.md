# How to rebuild "Radioactive Half-Life"

No video generation model was used. Every picture is calculated by the Python code in `src/`. `film.py` holds the scenes and their timing,
`gl.py` the glowing lamps, floor, candle, coins, flames, tree rings and Earth, and `eng.py` the drawing engine, lettering and film look.
They draw with OpenGL in software (Mesa llvmpipe), so no graphics card is needed. Four settings (cave wall, burnt stick, tree, uranium cube) are
still pictures made in Blender by the scripts in `src/bl/`; `film.py` lights and moves them. The voice is the open Kokoro text-to-speech model
reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each download checked by SHA-256
    bash build.sh             # makes half-life.mp4 and half-life.srt
    bash test.sh film.mp4     # optional: draws eight frames and compares them with a finished film (run build.sh, or its prepare step, first)

`REMAKE=1 bash build.sh` also draws the Blender pictures again, records the narration again and calculates the sound again. Without it, the
Blender pictures, line times and sound used in the published film are taken from this folder.
`STEP=prepare`, `plates`, `voice`, `sound`, `render` or `encode` runs one step only. `setup.sh` takes `NO_APT=1`, `NO_VOICE=1` and `NO_BLENDER=1`.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Prepare | `plates.py unpack` | `a/`: the eight Blender pictures (16-bit floats) and three small files with positions | 5 s |
| Blender pictures (REMAKE=1) | `bl/draw.py`, `bl/cave.py`, `bl/tree.py`, `bl/uran.py`, options in `build.sh` | the same files in `a/` | about 3 to 7 min each, two at a time |
| Voice (REMAKE=1) | `vo.py` | `audio/vo.wav`, `cues.json` (start and end of every sentence) | 1 min |
| Decay moments (REMAKE=1) | `times.py` | `film_times.py`: when the decays seen on screen happen, so that each tick can be heard | 1 s |
| Music and mix (REMAKE=1) | `audio.py` | `audio/mix.wav` | 30 s |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `seg.py`, once for each of 118 pieces of 48 frames, four at a time | `seg/000.mp4` to `seg/117.mp4` | about 25 min |
| Join and encode | the two ffmpeg commands at the end | `../half-life.mp4` | about 5 min |

Extra tools that the film does not need: `still.py` (single frames), `sheet.sh` (contact sheets), `asr.py` (listens to the narration and prints what it hears).

## Random numbers

All are seeded, so nothing changes from run to run. The decays are true random draws with fixed seeds in `film.py`: the 1,024 atoms use seed 15
(523, 256 and 129 atoms are left after one, two and three half-lives; averages 512, 256 and 128). Other seeds in `film.py` set the runs of 10, 100 and
10,000 atoms, the 40 fan lines, the lamps' places and the sparks. The sound uses seed 8, the horse seed 3, the cave seed 4, the tree seeds 11 and 5.

## Tested

In a new folder with another path that contains a space, after `NO_APT=1 bash setup.sh`, on the type of machine that made the film.

Eight frames against the published mp4 (which is compressed, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 168 | 7.00 s | 0.972 | 44.7 dB |
| 744 | 31.00 s | 0.983 | 47.6 dB |
| 1560 | 65.00 s | 0.979 | 44.6 dB |
| 2424 | 101.00 s | 0.995 | 51.6 dB |
| 3192 | 133.00 s | 0.980 | 45.7 dB |
| 3816 | 159.00 s | 0.981 | 46.9 dB |
| 4344 | 181.00 s | 0.976 | 45.5 dB |
| 5256 | 219.00 s | 0.982 | 47.6 dB |

Closer checks against the original working files:

- Pieces 11, 36, 74 and 90 were drawn again in full. All four files are byte for byte the originals.
- The middle frame of every one of the 118 pieces was drawn with the code in this folder and compared with the original piece: PSNR 44.9 dB or more in all, no visible difference.
- Voice: the whole narration (not only one line) and `cues.json` came out byte for byte the original.
- Decay moments and captions: identical. Sound mix: every sample identical.
- Encode, given the original pieces: 5,645 frames; the sound stream is identical to the published film (same MD5), both from the included sound and from the new mix.
  The pictures differ by the usual run-to-run noise of the encoder (PSNR 47 dB over a 6-second sample).
- Blender pictures: all eight were drawn again. They are not bit for bit the same (PSNR 65 to 72 dB against the originals, no pixel off by more than 2%), and
  the position files and the horse are identical. Seven film frames that use them were compared with the published film: SSIM 0.972 to 0.983, the same as with the originals.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing needed for the film is missing. Two things to know:
- The web fonts were converted to TTF before the film was made and that command was not kept. The TTF files are included.
- The ticks in the tree scene (2:20 to 2:28) do not fall exactly on the flashes seen there: the sound was mixed before one last change moved those flashes.
  Their number and pace are right. `times.py` repeats the original times, so the rebuilt sound is that of the film.

## What can differ

- ffmpeg's bit-rate cap (`-maxrate`, `-bufsize`) with several threads gives a slightly different file on each run. Compare pictures and sound, not checksums.
- The published file may carry extra provenance information added on upload.
- The film was made with a build of ffmpeg 6.1.1 and x264 that is not exactly Ubuntu's (see `versions.txt`). Another build may compress a little differently,
  and with REMAKE=1 give slightly different sound bytes. Without REMAKE=1 the published sound itself is joined.
- Another version of Mesa, or another processor, can change the drawing in the last digit, which nobody would see. The film used Mesa 25.2.8 with LLVM 20.1.2.

## Not yet tested

- The apt line of `setup.sh` (fetching Python 3.13 with uv was tried on its own and works), and a build of the whole film in one go on another machine.
- The complete drawing of all 118 pieces from this folder (four pieces and one frame of each other piece were drawn).
