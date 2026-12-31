# Rebuilding "Chaos" (4 min 30 s, 1920x1080, 24 frames a second)

Every frame is computed by the code in this folder; no video or image generation model is used. Made on Ubuntu 24.04 with 4 processor cores (Intel Xeon with AVX-512, see versions.txt), 16 GB of memory and no graphics card.

    bash setup.sh          # tools, Python packages, compiling: about 3 minutes
    bash build.sh          # the film: about 80 minutes on 4 cores
    bash test.sh FILM.mp4  # optional: draws 9 frames and compares them with the published film

The results are src/film/out/Chaos.mp4 and src/film/out/film.srt.

## Steps in build.sh

| Step | Command (in src/film unless noted) | Time | Writes |
|---|---|---|---|
| Weather (saved, remade with REMAKE_WEATHER=1) | in src/wx: ic.py, then run.py twice | about 60 min | src/wx/a.npy, b.npy, pert.npy |
| A thousand pendulums (saved) | mkcrowd.py | 20 s | cache/crowd.npy |
| Path of the Moon's shadow in 2186 (saved) | ecl.py | 5 s | cache/ecl.npy |
| Narration (saved, remade with REMAKE_SOUND=1) | vo.py | 2 min | audio/vo.wav, cues.json |
| Music, effects and mix (saved) | audio.py | 40 s | audio/mix.wav |
| Captions | srt.py | 1 s | out/film.srt |
| Picture, in 135 pieces of 2 s | rs.sh 4 0 1 2 ... 134 | about 75 min | seg/000.mp4 to seg/134.mp4 |
| Join, loudness, encode | final.sh | 3 min | out/Chaos.mp4 |

REMAKE=1 also remakes the two saved files in cache/. vo.py writes audio/vo.wav; audio.py reads that file, so unpack audio/vo.flac to audio/vo.wav first if you only want to mix again.

What the main files do: dp.cpp and dp.py solve the motion of the double pendulums; pend.py and pt.cpp draw them by tracing light paths; film.py holds all 14 scenes; gl3.py and eng.py draw globes, text and lines; script.py holds the narration.

Checks: dp.py (energy is conserved to about 1 part in a million million), t2.py (when each pair parts), src/wx/stats.py (how fast the twin Earths drift apart), src/wx/anl.py (how much two good weather maps of the same day disagree), asr.py (proofreading the narration; needs the speech recogniser of INPUTS.md in models/).

## Random numbers

All seeds are fixed in the code: the twin Earth's starting temperature error (seed 1, run.py), the starting spread of the thousand pendulums (seed 5, mkcrowd.py), the light paths (from the frame number), stars, blurred lights and music.

## What can differ

- pt.cpp and crowd.cpp are compiled for the processor they run on (-march=native -ffast-math), so another processor can change the fine grain of a pixel.
- The pair of pendulums started a proton's width apart can part slightly earlier or later on another processor, because rounding in the last digits matters. That is chaos, and the film says "about 14 seconds" for it.
- The weather runs can differ in the later days on another processor for the same reason. Use the saved results to get the same Earths.
- The final x264 encode has a bit-rate cap and several threads, so the file itself can differ slightly from run to run.
- In the original run, the first forecast was stopped after day 25 and the second at its save on day 20. The film uses days 0 to 19.5 only.

## Tested (in a clean folder whose path has a space, on the processor named in versions.txt)

- Narration recorded again with vo.py and mixed again with audio.py: both identical to the originals, sample for sample. cues.json is identical too.
- Captions, cache/crowd.npy and cache/ecl.npy remade: identical byte for byte.
- Nine frames drawn with test.sh and compared with the published film (SSIM): 0:03 0.956, 0:20 0.956, 0:46 0.955, 1:03 0.958, 1:21 0.959, 1:55 0.958, 2:09 0.955, 2:52 0.955, 4:00 0.948. The film has fine grain that the final encode smooths, which keeps this below 0.97 (PSNR is about 40 dB). Two frames (0:20 and 2:52) were also drawn in the original working folder and are identical pixel for pixel.
- final.sh was run as written to make the published file.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None.

## Not yet tested

- setup.sh on an empty machine (its compile commands were run as written; the Python packages are the pinned ones used for the film).
- The two weather runs were not repeated. The saved results are the ones in the film.
- A full build.sh from start to finish.
- This is the corrected cut: pieces 049 to 069 were redrawn after a fact-check (finer time steps for the pendulums, two numbers in the printed table). The other pieces are from the first cut, drawn with twice as coarse a time step, which moves the pendulums there by less than about 0.1 mm. Small label edits were also made while they were drawn. Sample frames from the earliest ones match newly drawn frames at the level of the encode (PSNR 40 to 43 dB).

