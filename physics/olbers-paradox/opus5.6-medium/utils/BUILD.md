# Rebuild "Olbers' Paradox" from an empty machine

Made on Ubuntu with Python 3.13, 4 processor cores, 16 GB of memory and no graphics card. Exact versions and the processor name are in versions.txt. The archive can be unpacked anywhere: every script finds its own folder.

```
tar xzf source.tar.gz && cd olbers-paradox
bash setup.sh            # system packages, pinned Python packages, voice model, inputs put in place
bash test.sh film.mp4    # optional: draws six frames and compares them with the published film
bash build.sh            # makes the film: deliver/Olbers' Paradox.mp4 and .srt
```

setup.sh accepts NO_APT=1, NO_PIP=1 and NO_VOICE=1. build.sh uses the recorded narration, the finished sound mix and the finished Blender stills in this archive. To make those again too, run it with REMAKE_VOICE=1, REMAKE_SOUND=1 or REMAKE_STILLS=1.

| Step | Script | Writes | Time on 4 cores |
|---|---|---|---|
| Star list and star colours | src/prep.py | a/stars.npy, a/bb.npz, a/gal.npz | 10 s |
| Narration (Kokoro, voice af_heart, speed 0.95) | src/vo.py | vo/vo.wav, src/cues.json | 2 min |
| Photoreal stills (Blender, processor only) | bl/stills.sh | pl/*.npy, bl/t/forest_*.exr | about 60 min |
| Music, effects and mix | src/audio.py | vo/mix.wav, then vo/mix.flac | 1 min |
| Subtitles | src/srt.py | deliver/*.srt | 1 s |
| Every frame, in 118 pieces of 2 seconds | src/run.sh, src/seg.py, src/film.py | seg/*.mp4 | about 35 min |
| Join, sound level, final encode (the final ffmpeg command) | src/enc.sh | deliver/*.mp4 | 6 min |
| Check for one-frame jumps | src/glitch.py | text | 1 min |

Fast camera moves (0:08 to 0:16, 2:17 to 2:36, 2:39 to 2:44, 2:55 to 3:01) and the moving wave (3:18 to 3:26) are listed as jumps by glitch.py. They were looked at and are plain motion.

Other tools: `cd src && python3 film.py folder 12.5 80 150` draws single frames (times in seconds). `python3 src/phys.py` prints the numbers behind the script. `cd src && python3 asr.py ../vo/mix.wav` writes down what the voice says, using the Whisper model named in INPUTS.md.

## Random numbers

Every random choice has a fixed seed written in the code (star positions, trees, grass, grain, dither, sound). Blender's own sampling seed is its default, 0.

## What should match

With the included stills and sound, the frames should be the same on the same kind of processor. On another processor the last digits can differ, because the star renderer is compiled for the machine it runs on (numba). Blender's noise removal can differ too, so new stills look the same but need not match bit for bit.

In the wide lake stills parent and child stand with hands just apart (option apart=1). In the close-up they hold hands. Both are as used in the film.

## Tested

The archive was unpacked into a new folder with a different path (one with a space in it), on the machine that made the film.

- Four 2-second pieces (from 0:06, 0:56, 2:06 and 3:20) were drawn again: byte for byte the same files as the ones in the film.
- The film was corrected once (captions at 3:13 and 3:27). Three more pieces (0:08, 3:14, 3:28) drawn from this final archive also match byte for byte.
- The whole narration, the timings, the subtitles and Poe's book (a Blender still) were made again: byte for byte the same. The music and mix gave the same samples; only a date inside the WAV file differs.
- test.sh against the published film: 4.0 s PSNR 40.4 dB SSIM 0.9385 mean difference 1.88 of 255; 32.0 s PSNR 37.0 dB SSIM 0.9610 mean difference 2.52 of 255; 54.0 s PSNR 40.1 dB SSIM 0.9467 mean difference 1.95 of 255; 121.0 s PSNR 39.6 dB SSIM 0.9439 mean difference 2.06 of 255; 172.0 s PSNR 41.4 dB SSIM 0.9446 mean difference 1.67 of 255; 225.0 s PSNR 40.0 dB SSIM 0.9214 mean difference 1.93 of 255. The gap is the film grain, which video compression smooths out. The frames before compression are identical, as the first point shows.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The full build was not repeated from start to finish on a second machine, and setup.sh was run without its package installs (NO_APT, NO_PIP).

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The lake, forest and window stills were not made a second time from this archive.
