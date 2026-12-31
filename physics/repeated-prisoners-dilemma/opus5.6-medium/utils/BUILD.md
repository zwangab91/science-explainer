# Rebuilding "The Repeated Prisoner's Dilemma" (4 min, 1080p, 24 frames a second)

The film is computer code, not the output of a video generation model. JavaScript (three.js) draws each of the 5,749 frames in a browser without a window. C, Python and the original 1980 Fortran programs make the results on screen. The voice is an open-source text-to-speech model, Kokoro.

## Quick start

On Ubuntu 24.04, x86-64, with no graphics card needed:

    # system packages: the apt-get line is at the top of setup.sh
    bash setup.sh                         # NO_VOICE=1 skips the 350 MB voice model
    bash test.sh "The Repeated Prisoner's Dilemma.mp4"   # six frames, compared with the film
    bash build.sh                         # the whole film
    SOURCES=1 bash setup.sh; REMAKE=1 bash build.sh      # the whole film, remaking everything else too

The result is `build/out/The Repeated Prisoner's Dilemma.mp4`. `WORK=folder` works somewhere else, `JOBS=n` sets the number of render workers. If it stops, run it again: finished frames are kept. To redraw them, empty `build/fr`.

## Steps

Times are from a 4-core Intel Xeon.

| Step | Code | Writes | Time |
|---|---|---|---|
| 0. Install | `setup.sh` | `tools/`, `src/web/node_modules/` | 1 to 2 min |
| 1. Rerun the tournament (1,000 contests, four at once), run the grid of lights, recolor the people | `src/sim/tourney.c`, `an.py`, `data.py` (uses `grid.py`), `src/conv.py` | `sim/*.csv`, `sim/*.bin`, `web/data.json`, `web/a/*` | about 2 min |
| 2. Narration, timing, subtitles | `src/script.py` (the words), `tts.py`, `srt.py` | `out/vo.wav`, `web/timeline.json`, `out/film.srt` | about 1 min |
| 3. Music, effects and mix | `src/audio.py` | `out/mix.wav` | about 1 min 30 s |
| 4. Draw the frames | `src/web/render.mjs`, `main.js` (camera, blur, glow, film look), `sets.js` (pawns, lamps, floor), `trench.js` (no man's land), `shots.js` (all shots) | `fr/000000.jpg` to `fr/005748.jpg` | about 60 min with 4 workers |
| 5. Encode | `src/encode.sh` | the mp4 | 5 to 7 min |

Steps 1 to 3 are skipped by default, because their results are in `data/`. `REMAKE=1` runs them.

`web/timeline.json` holds the start and end of every spoken line. Pictures and effects are timed from it, so if you change the script, the film follows the new voice.

## Random numbers

All are seeded.

- Tournament: contest number n (0 to 999) uses n + 1 times a fixed constant as its seed, in `tourney.c`.
- Grid of lights: 61 by 61, 3% gold, numpy seed 3, then shifted so that a gold pair sits in the middle. `data.py` picks the first seed below 400 with a pair and a lone light near each other.
- Mistake check (`extra.py`, not part of the build): seed 1.
- Ground, wire, tree and sandbag shapes, and film grain, use a small seeded generator in `web/util.js`.
- Sound: fixed seeds in `audio.py`.

## Checks used while making the film

- `sim/an.py` prints averages, ranks, how many opponents each program outscored, and which programs never cheat first against Tit for Tat.
- `sim/extra.py` prints the effect of 1% mistakes with and without forgiveness, and how likely another meeting must be.
- `sim/grid.py` prints how a lone light, a pair, a 2 by 2 and a 3 by 3 block fare for 1 to 20 rounds.
- `asr.py` listens to the narration with a speech recognizer. It needs `sherpa_onnx==2.0.4` and the model `sherpa-onnx-whisper-base.en`, which `setup.sh` doesn't install.

## Tested

The archive was unpacked into a new folder with a different path, containing a space. `setup.sh` ran there and fetched everything, with all checksums correct.

- **Frames:** six frames drawn there with `test.sh` and compared with the published mp4: 5.0 s SSIM 0.985, 41.7 s 0.989, 79.2 s 0.990, 132.5 s 0.991, 179.2 s 0.987, 231.7 s 0.991. Against the original frames, before video compression, two were identical and four differed by less than 0.1 of 255 levels on average.
- **Tournament, grid of lights, people, narration (all 40 lines), timing, subtitles and sound mix:** all remade there and identical, byte for byte, to the ones used in the film.
- **Encode:** the published file was made with `src/encode.sh`.
- **Corrected cut:** one narration line (3:33) was re-recorded later, with its pause shortened by the same amount, so every other line and every frame keeps its time. The new sound was joined to the unchanged picture stream with the sound settings in `encode.sh`. `build.sh` gives this corrected film directly. The six frame tests above still hold, because the picture stream is identical.
- **Glitches:** every frame was compared with its neighbors to find one-frame flashes. None are left.

## What can differ

- On another kind of processor, the voice and the sound can differ in the last digits, and frames by tiny amounts along edges. Even on the same machine a few frames differ very slightly, too little to see.
- Some frames were drawn just before small corrections elsewhere in the film. The final code draws the same picture for them.
- The tournament draws random numbers in the same order everywhere, but another Fortran compiler could round a few of the old programs differently.
- x264 output depends on its version and on the number of threads (6 here).

## Not yet tested

- A complete second draw of all 5,749 frames.
- A run on a different kind of processor.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known: every file the film uses is included or fetched by `setup.sh`.
