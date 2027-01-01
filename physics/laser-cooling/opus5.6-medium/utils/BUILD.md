# Rebuild "Laser Cooling" from an empty machine

Made on Ubuntu 24.04, x86_64, Python 3.13, 4 processor cores, 16 GB memory, no graphics card. Exact versions are in versions.txt. Unpack anywhere; every path is relative to this folder.

    ./setup.sh     # tools and compiler step, about 2 minutes
    ./build.sh     # the film: src/out/film.mp4 and src/out/film.srt, about 2 hours on 4 cores

`build.sh` uses the recorded narration and sound mix. To make both again: `WITH_VOICE=1 ./setup.sh`, then `REMAKE=1 ./build.sh`.

## What build.sh does

| Step | Command (inside src/) | Time | Writes |
|---|---|---|---|
| Cooling, photon by photon | `python3 phys.py` | 10 s | results.json, cache/mc.npz, cache/sis.npy |
| Bowling ball hit by table-tennis balls | `python3 -c "import sets; sets.bowl_sim()"` | 1 s | cache/bowl3.npz |
| Unpack the recordings | `flac -d` | 1 s | audio/vo.wav, audio/mix.wav |
| or record the voice again | `python3 vo.py` | 3 min | audio/vo.wav, cues.json |
| and make music, effects and mix again | `python3 audio.py` | 30 s | audio/mix.wav |
| Captions | `python3 srt.py` | 1 s | out/film.srt |
| Pictures, 4 at a time | `./all.sh` | 1.5 to 2 h | seg/000.mp4 to seg/143.mp4, 2 s each |
| Join, set loudness, encode | `./final.sh` | 5 min | out/film.mp4 (6,887 frames, 1920x1080, 24 a second) |

If `all.sh` is stopped, run it again: it makes only the missing pieces. `final.sh` refuses to run unless all 144 are there. The bowling simulation must run before `all.sh`, because the parallel workers all read its result.

## Random numbers

Every random number has a fixed seed, written in the code (`default_rng(...)`). Pictures are seeded by their frame number, so the order of rendering does not matter.

## What comes out identical

On the same kind of processor with the versions listed: physics, narration, captions and pictures come out identical, and the sound mix differs by about one part in ten million. The path tracer is compiled with `-march=native -ffast-math`, and other library versions may round differently, so on another processor single pixels may differ slightly. The last encode is by libx264 with several threads; its file is not expected to be byte-identical, but it looks the same.

## The scripts

| File in src/ | Job |
|---|---|
| script.py | narration text and pauses |
| vo.py, cues.json | voice recording, and the time of every sentence; all scenes read cues.json |
| phys.py, results.json | cooling simulation and the numbers quoted |
| pt.cpp, ptlib.py, oid.py | path tracer and denoiser |
| sets.py | burning glass, vacuum chamber, bowling lane, cup, fountain clock |
| sea.py | sea and boats |
| eng.py, gl3.py | drawing on the processor through OpenGL |
| film.py | all scenes and their timing |
| seg.py, all.sh, order.txt | render the pieces |
| audio.py | music, effects, mix |
| still.py, sheet.sh, labelcheck.py, asr.py | checking tools only: stills, label overlaps, sheets of stills, speech check (needs the optional speech model) |

## Tested

The archive's contents were unpacked into a new folder with a different path, on the machine that made the film.

| What | Result |
|---|---|
| Cooling simulation again | results.json identical |
| All of the narration recorded again (`vo.py`) | identical to the recording, sample for sample; sentence times identical |
| Music, effects and mix again (`audio.py`) | largest difference 0.00000012 of full scale |
| Captions again | identical |
| Frames at 48, 130, 164 and 283 s against the working folder | identical, no pixel differs |
| Seven new frames against the finished mp4 (table below) | match; the mp4 is compressed, which removes the fine film grain |

| Frame (time) | SSIM, brightness | SSIM with grain smoothed (blur of 2 pixels) | PSNR |
|---|---|---|---|
| 240 (10.0 s) | 0.962 | 0.998 | 40.2 dB |
| 1200 (50.0 s) | 0.962 | 0.999 | 40.8 dB |
| 2400 (100.0 s) | 0.959 | 0.998 | 35.0 dB |
| 3936 (164.0 s) | 0.962 | 0.996 | 37.9 dB |
| 5208 (217.0 s) | 0.960 | 0.993 | 38.9 dB |
| 6156 (256.5 s) | 0.964 | 0.998 | 40.3 dB |
| 6792 (283.0 s) | 0.963 | 0.999 | 40.8 dB |

SSIM here uses a Gaussian window of 1.5 pixels on 8-bit brightness. Every new frame matches its own frame in the film better than the one before it. When comparing with ffmpeg, seek to half a frame before the wanted one and add `-fps_mode passthrough`, or it repeats a frame and compares the wrong pair.

## Corrected cut

One sentence was changed after an independent fact-check ("The best cesium clocks toss ...", 4:14). It is placed so that it ends at the same moment as before, so every other sentence and every picture is unchanged. The published film has the original picture stream with the new sound; this package holds the new narration and mix, and build.sh gives the corrected film directly. The frame comparisons above were made before the change, the voice, mix and caption tests after it.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- The font files came through npm; the package version was not recorded, so check them by the SHA-256 in INPUTS.md. They are included.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- Not tried on a different processor. The installs in setup.sh were not run on an empty machine; the compile step, the voice model checksums and every step after that were.
- The whole film was not rendered a second time, only the frames above.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 413 | 17.21 | 0.979453 | 45.844252 |
| 1515 | 63.12 | 0.982484 | 47.372396 |
| 2755 | 114.79 | 0.980807 | 45.739208 |
| 3926 | 163.58 | 0.978563 | 44.171512 |
| 5097 | 212.38 | 0.976868 | 44.302071 |
| 6268 | 261.17 | 0.978921 | 45.286345 |
