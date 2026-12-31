# How to rebuild "Synchronization"

Length 4:05.8, 1920x1080, 24 frames a second, 5,900 frames. Built on a 4-core Linux machine without a graphics card.

    bash setup.sh        # about half a minute: Python, Node packages and the browser, all inside this folder
    bash build.sh        # about an hour and a half: src/out/Synchronization.mp4 and film.srt
    bash test.sh "path/to/Synchronization.mp4"   # optional: draws six frames and compares them with a film file

A plain build uses the recorded narration and mix (recorded/) and the saved simulations and textures. To make those again as well (needs g++):

    bash setup.sh all    # also fetches the voice model (330 MB) and the proofreading model
    REMAKE=1 bash build.sh

| Step | Script (in src/) | What it does | Time |
|---|---|---|---|
| script | script.py | narration text and pauses, to script.json; say.json holds one respelling (Christiaan) | 1 s |
| voice | tts.py | Kokoro, voice af_heart, speed 0.96, to out/vo.wav and web/timeline.json (start of every sentence; all pictures are timed from it) | 2 min |
| time map | maps.py | which moment of each simulation is shown when, for pictures and sound alike | 1 s |
| simulations | sims.sh | see below, to web/sim | 2 min |
| textures | tex.py | wood and plaster; seed 3. It also writes a few textures this film does not use | 30 s |
| sound | audio.py | music, and one click per simulated tick; numpy, seed 4; to out/mix.wav | 30 s |
| subtitles | srt.py | out/film.srt | 1 s |
| pictures | render.sh, web/ | three.js drawn by headless Chrome, 4 workers, one JPEG per frame in src/fr. Each frame averages four or more drawings, for motion blur and soft focus. Frames already there are skipped | about 80 min |
| check | glitch.py | looks for missing frames and single-frame flashes | 1 min |
| film | finish.sh | ffmpeg, H.264 crf 17, AAC 256 kbit/s, sound lowered by 0.8 dB | 5 min |

asr.py proofreads the narration with Whisper. sheet.py makes contact sheets. sim/checks.sh repeats the checks behind the claims (results in sim/checks.txt).

## The simulations
| File | What | Random seed |
|---|---|---|
| sim/sim.h, export.cpp | exact equations for metronomes on a board that rolls: 24 on a rolling board (a), on a board held still (f, and f10 ten minutes later), with one set 25% faster (o), one alone (s), two (p) | 1, in the code |
| sim/huy.cpp | Huygens' two clocks on a heavy frame, 30 minutes | none |
| sim/swarm.py | 1,000 fireflies | 7 |
| sim/cells.py | 2,200 heart cells | 5 |
| heart.py | heart shape | none |

## What comes out the same
The pictures are a fixed function of time: no clock and no unseeded random numbers.

## What can differ
Another processor may round the last digits differently in the simulations, voice and pictures. Metronomes are sensitive to their start, so use the saved simulations if you need the same film. Another x264 version gives a slightly different file.

## Tested
The archive was unpacked into a new folder with a space in its path, then setup.sh all, the voice, simulation, texture and sound scripts, and six frames were run.

- Every simulation file, every texture used, the whole narration and the whole mix came out identical, byte for byte, on the building machine.
- Six frames:

| Frame (time) | Against the original frame | Against the published mp4 (SSIM, PSNR) |
|---|---|---|
| 290 (12.1 s) | identical, byte for byte | 0.964, 36.4 dB |
| 1300 (54.2 s) | identical, byte for byte | 0.968, 37.5 dB |
| 3400 (141.7 s) | identical, byte for byte | 0.909, 37.1 dB |
| 4640 (193.3 s) | identical, byte for byte | 0.966, 37.8 dB |
| 5181 (215.9 s) | identical, byte for byte | 0.956, 37.8 dB |
| 5450 (227.1 s) | identical, byte for byte | 0.961, 36.2 dB |

The mp4 column is lower than 1 only because H.264 smooths fine texture in dark scenes.

## Not yet tested
A full rebuild of all 5,900 frames in a new folder, and any machine other than the building one. Some scenes were redrawn after the first full render, for corrections (frames 0 to 571, 3201 to 3691, 3903 to 4184, 4565 to 4770, 5152 to 5250). The code here is the final one and draws the corrected film directly.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.
