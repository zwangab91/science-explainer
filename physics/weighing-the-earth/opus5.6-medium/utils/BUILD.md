# How to rebuild "Weighing the Earth"

Length 4:19.9, 1920x1080, 24 frames a second, 6,239 frames. Built on a 4-core Linux machine without a graphics card.

    bash setup.sh        # about half a minute: Python, Node packages and the browser, all inside this folder
    bash build.sh        # about an hour: src/out/Weighing the Earth.mp4 and film.srt

A plain build uses the recorded narration and mix (recorded/) and the saved textures and 3D models. To make those again as well:

    bash setup.sh all    # also fetches the voice model (330 MB) and the proofreading model
    REMAKE=1 bash build.sh

| Step | Script | What it does | Time |
|---|---|---|---|
| script | script.py | narration text and pauses, to script.json; say.json holds how numbers are spoken | 1 s |
| voice | tts.py | Kokoro, voice af_heart, speed 0.96, to out/vo.wav and web/timeline.json (start of every sentence; all pictures are timed from it) | 2 min |
| sound | audio.py | music and effects made with numpy, random seed 4, mixed to out/mix.wav (-15.1 LUFS, peak -1.2 dB) | 35 s |
| textures | tex.py | wood, lead, plaster, ivory, sand; seed 3 | 30 s |
| ground | get_terrain.py | real elevation around Schiehallion | 5 s |
| shed | shed.py 12, lmpack.py | Blender: the shed and apparatus to Cavendish's sizes, with soft light baked in (12 samples; seed 5) | 90 s |
| figure | man.py | Blender: Cavendish, from two Rocketbox people, posed and dressed. `man.py look` also saves three test views in /tmp/man | 10 s |
| numbers | figures.py | every number said or shown, from his published sizes | 1 s |
| pictures | render.sh, web/ | three.js drawn by headless Chrome, 4 workers, one JPEG per frame in src/fr; frames already there are skipped | about 50 min |
| check | glitch.py | looks for missing frames and single-frame flashes | 1 min |
| film | finish.sh | ffmpeg, H.264 crf 17, AAC 256 kbit/s | 5 min |

asr.py proofreads the narration with Whisper. st.sh and mont.py make contact sheets.

## What comes out the same
The pictures are a fixed function of time: no clock and no unseeded random numbers. JavaScript randomness uses a seeded generator in kit.js. Blender's baked light may differ in the last digits on another processor; the saved models avoid that. Another x264 version gives a slightly different file size.

The film was rendered with a repackaged build of the same Chrome version that setup.sh downloads. Lettering in the public build needs three switches (font hinting off, no LCD text, sRGB), which are set in render.mjs.

## Tested
The archive was unpacked into a new folder, setup.sh and build.sh were run, and six frames were compared.

| Frame (time) | Against the original frame | Against the published mp4 |
|---|---|---|
| 250 (10.4 s) | identical, bit for bit | 36.8 dB |
| 1550 (64.6 s) | 54.8 dB | 37.7 dB |
| 3100 (129.2 s) | 43.3 dB (lettering edges only) | 39.3 dB |
| 4100 (170.8 s) | 53.6 dB | 37.4 dB |
| 5000 (208.3 s) | 49.1 dB | 36.4 dB |
| 6050 (252.1 s) | identical, bit for bit | 37.1 dB |

The frames differ only where there is lettering, by a fraction of a pixel. The mp4 column is lower because H.264 smooths fine texture and its color rounding makes the picture about 1% darker; ssim there runs from 0.84 (dark grass) to 0.99. The original frames, compared with the mp4, give the same figures.
One narration line was recorded again ("Newton thought it was hopeless."): same length, largest difference 0.00003 of full scale. The REMAKE=1 route was not run from start to finish in the test folder; each of its scripts was run on the building machine.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## Not yet tested

Nothing is missing here. These points simply have not been tried yet:

- The Blender models and light maps were not rebuilt in the test folder, so whether they come out bit for bit the same is unproven; the saved ones are included. The narration and mix in recorded/ are the ones used in the film.

## Quick check on a clean machine

After `setup.sh`, `bash test.sh film.mp4` draws six frames and prints how closely they match the published film. It was added on 1 January 2027 by the Claude that keeps this repository, and was tried on an empty Ubuntu 24.04. There it gave:

| Film frame | Time (s) | SSIM | PSNR (dB) |
|---|---|---|---|
| 374 | 15.58 | 0.991538 | 45.573518 |
| 1372 | 57.17 | 0.991177 | 45.061346 |
| 2495 | 103.96 | 0.991450 | 44.150728 |
| 3555 | 148.12 | 0.981139 | 43.381012 |
| 4616 | 192.33 | 0.990961 | 44.651481 |
| 5677 | 236.54 | 0.989456 | 44.920137 |
