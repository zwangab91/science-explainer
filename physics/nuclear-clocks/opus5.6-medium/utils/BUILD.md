# Rebuild "Nuclear Clocks" from an empty machine

Made on Ubuntu 24.04, x86_64, Python 3.13, 4 processor cores, 16 GB memory, no graphics card. Exact versions are in versions.txt. Unpack anywhere; every path is relative to this folder.

    ./setup.sh     # tools and compiler step, about 2 minutes
    ./build.sh     # the film: src/out/film.mp4 and src/out/film.srt, about 2 hours on 4 cores

`build.sh` uses the recorded narration and sound mix. To make both again: `WITH_VOICE=1 ./setup.sh`, then `REMAKE=1 ./build.sh`.

## What build.sh does

| Step | Command (inside src/) | Time | Writes |
|---|---|---|---|
| All numbers, and one day of the feedback loop | `python3 phys.py` | 5 s | results.json, cache/servo.npz |
| Pack the 229 balls of the nucleus | `python3 -c "import sets; sets.pack()"` | 5 s | cache/nuc.npz |
| Unpack the recordings | `flac -d` | 1 s | audio/vo.wav, audio/mix.wav |
| or record the voice again | `python3 vo.py` | 3 min | audio/vo.wav, cues.json |
| and make music, effects and mix again | `python3 audio.py` | 30 s | audio/mix.wav |
| Captions | `python3 srt.py` | 1 s | out/film.srt |
| Pictures, 4 at a time | `./all.sh` | 1.5 to 2 h | seg/000.mp4 to seg/135.mp4, 2 s each |
| Join and encode (with the published sound, or with the loudness step when REMAKE=1) | `./final.sh` | 5 min | out/film.mp4 (6,509 frames, 1920x1080, 24 a second) |

If `all.sh` is stopped, run it again: it makes only the missing pieces. `final.sh` refuses to run unless all 136 are there. The packing step must run before `all.sh`, because the parallel workers all read its result. The land map `land.npz` is included; `python3 land.py land-110m.json` makes it again (address in INPUTS.md).

## Random numbers

Every random number has a fixed seed, written in the code (`default_rng(...)`). Pictures are seeded by their frame number, so the order of rendering does not matter.

## What comes out identical

On the same kind of processor with the versions listed: physics, narration, captions and pictures come out identical, and the sound mix differs by about one part in ten million. The path tracer is compiled with `-march=native -ffast-math`, and other library versions may round differently, so on another processor single pixels may differ slightly. The last encode is by libx264 with several threads; its file is not expected to be byte-identical, but it looks the same.

## The scripts

| File in src/ | Job |
|---|---|
| script.py | narration text and pauses |
| vo.py, cues.json | voice recording, and the time of every sentence; all scenes read cues.json |
| phys.py, results.json | feedback loop simulation and every number quoted |
| pt.cpp, ptlib.py, oid.py | path tracer and denoiser |
| sets.py | crystal and match, pendulum, laser table, nucleus |
| land.py, land.npz | dotted world map |
| eng.py, gl3.py | drawing on the processor through OpenGL |
| film.py | all scenes and their timing |
| seg.py, all.sh, order.txt | render the pieces |
| audio.py | music, effects, mix |
| still.py, sheet.sh, labelcheck.py, asr.py, ../test.sh | checking tools only: stills, label overlaps, sheets of stills, speech check (needs the optional speech model) |

## Corrected cut

Three on-screen labels were changed after an independent fact-check (at 0:05, 3:02 and 3:16, the last again at 4:12). The voice and sound are unchanged, and this package gives the corrected film directly. The voice, mix and caption tests below were made before the change, the six frames and the numbers after it.

## Tested

The archive was unpacked into a new folder whose path contains a space, on the machine that made the film.

| What | Result |
|---|---|
| All numbers and the feedback loop again (`phys.py`) | results.json identical |
| All of the narration recorded again (`vo.py`) | identical to the recording, sample for sample; sentence times identical |
| Music, effects and mix again (`audio.py`) | largest difference 0.0000001 of full scale |
| Captions again | identical |
| Joining and encoding the original 136 pieces (`final.sh`) | 6,509 frames, 271.2 s, same sound stream |
| Six new frames against the finished mp4 (`bash test.sh "Nuclear Clocks.mp4"`) | match; the mp4 is compressed, which removes the fine film grain |

| Frame (time) | SSIM, brightness | SSIM with grain smoothed (blur of 2 pixels) | PSNR |
|---|---|---|---|
| 144 (6.0 s) | 0.963 | 0.999 | 41.2 dB |
| 888 (37.0 s) | 0.964 | 0.999 | 40.8 dB |
| 1900 (79.2 s) | 0.965 | 0.995 | 35.9 dB |
| 2880 (120.0 s) | 0.963 | 0.995 | 40.4 dB |
| 4400 (183.3 s) | 0.968 | 0.995 | 38.6 dB |
| 5450 (227.1 s) | 0.962 | 0.995 | 41.4 dB |

SSIM here uses a Gaussian window of 1.5 pixels on 8-bit brightness.

## What can differ

- The pictures, if the processor or library versions are different (see "What comes out identical").
- The mp4 file itself: x264 with a bit-rate cap and several threads gives a slightly different file each time.
- Two comparisons with the same film file on another computer can disagree in size and checksum if the copy was given a content-credentials block. Compare streams instead.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## Not yet tested

- The installs in setup.sh on an empty machine. The compile step and every step after it were run.
- A second render of the whole film; only the frames above.
- A different processor.
