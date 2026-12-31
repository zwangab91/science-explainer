# The Fourier Transform: how to rebuild the film

4 minutes 14 seconds, 1920 x 1080, 24 frames a second. Python only: moderngl on the processor (Mesa llvmpipe) for the drawn scenes, Blender (bpy) for the café, Kokoro for the voices, numpy for all sound.

    bash setup.sh            # once, as root, Ubuntu 24.04 with Python 3.13
    bash build.sh            # everything; or one step: data | plates | voice | photo | sound | render | encode
    bash test.sh film.mp4    # six frames against a film file

Paths are relative to this folder. The café pictures, song index and voice clips are included; `REMAKE=1 bash build.sh` makes them again.

| Step | Files | What it does | Time on 4 cores |
|---|---|---|---|
| plates | `bl/cafe.py`, `bl/q.sh` | ten layers of the café (table, screen light, room, two groups of people; wide and close) into `a/` | about 45 min |
| data | `dsp.py`, `prep.py` | song, café sound, 1,000 invented songs and their index, the match test, landscape, stars, clef | about 3 min |
| voice | `script.py`, `vo.py`, `srt.py` | narration, cue times, subtitles | 2 min |
| photo | `still.py`, `prep.py` | the film's frame at 5 s taken apart into cosine waves | 15 s |
| sound | `audio.py` | music, effects, café and voice into `audio/mix.wav` | 20 s |
| render | `film.py`, `kit.py`, `eng.py`, `seg.py`, `rs.sh` | 128 pieces of 2 s | about 45 min |
| encode | `final.sh` | joins the pieces, sets loudness, writes the mp4 | 4 min |

Order matters: `photo` needs `voice` and `plates`; `render` needs all others.

Random numbers have fixed seeds: song 5, café 3, invented songs 1000 to 1999, sung version 9, music 8, café bottles 4, dust 4, air dots 2.

`recorded/` holds the narration and the final sound mix as FLAC, the published film's own compressed sound (m4a, joined by `final.sh` unless `REMAKE=1`), and the subtitles.

## What can differ
- Blender noise and numpy rounding on another processor. x264 with several threads can give a file that differs by a few bytes.
- Phonemes come from espeak-ng inside the pinned package; another version can change a word.

## Tested
The package was unpacked into a new folder with a space in its path, on the same machine.
- Test frames at 5, 42, 84, 119, 164 and 194 s: identical, pixel for pixel, to the original code's frames (first cut). Against the compressed film: PSNR 38.6 to 41.2 dB, SSIM 0.949 to 0.961. The fine film grain, which compression softens, keeps SSIM below 0.97.
- Three 2 s pieces rendered again (4 to 6, 40 to 42 and 118 to 120 s): identical files.
- This package makes the second cut. It differs from the first only in labels: the wave labels at 0:30 to 0:42, "Lagrange and others" at 1:29, and a caption about compressed heights at 2:37 to 2:45. The test frames at 42 and 164 s were compared with the second cut's film.
- One voice clip deleted and made again: identical. Narration, cue times, subtitles, match test, clef, stars and photo: identical. Sound mix: every sample identical (only the WAV header differs).
- Join and encode: run on the first three pieces.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.

## Not yet tested
- A rebuild on a second machine, a clean run of `setup.sh`, and `REMAKE=1` from start to finish. Each step was run once on the machine named in `versions.txt`.
