# How to rebuild "Ghost Particles in Antarctic Ice"

No video generation model was used. Every picture is drawn by the JavaScript in `src/app/`, using the 3D library three.js. A script opens
the page in Chrome without a window, asks for the picture at each moment, and saves it. ffmpeg joins the 7,821 pictures with the sound.
The voice is the open Kokoro text-to-speech model reading `src/script.py`. The music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh             # pinned tools and downloads, each checked by SHA-256
    bash build.sh             # makes ghost-particles-ice.mp4 and ghost-particles-ice.srt
    bash test.sh film.mp4     # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also recalculates the light in the ice and the sky map, records the voice again and remakes the sound. Without it,
the results included here are used. `STEP=prepare`, `voice`, `sound`, `render` or `encode` runs one step only. Keep about 7 GB of disk free.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Light in the ice (REMAKE=1) | `phys/light.py` | `app/tex/doms.json`, and `.json` and `.bin` for muon, bert and ernie | 45 s |
| Sky map (REMAKE=1) | `phys/sky.py` | `app/tex/sky.bin`, `app/tex/skyz.bin`, and prints the odds quoted in the film | a few seconds |
| Voice (REMAKE=1) | `tts.py` | `out/vo.wav`, `app/timeline.json` (start and end of every sentence) | 1 min |
| Sound (REMAKE=1) | `audio.py` | `out/mix.wav` | 1 min |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `app/render.mjs`, four at a time | `fr/000000.jpg` to `fr/007820.jpg` | about 15 to 25 min |
| Join and encode | the last ffmpeg command | `../ghost-particles-ice.mp4` | 3 min |

## Where things are

- `script.py`: the narration, line by line, with the scene each line belongs to and the pause after it.
- `app/film.js`: when each scene starts, tied to the narration.
- `app/s1.js`: the Pole, the dive, the glass sensor, the cosmic messengers.
- `app/s2.js`: cubes of ice, bubbles and clear ice, the drilling, IceCube as a whole.
- `app/s3.js`: the hit, light and muon in ice, reading the track, the rain of muons.
- `app/s4.js`: the Earth as a filter, Bert and Ernie, the 28 flashes, the sky map, the galaxy and its core, the ending.
- `app/a.js`: the detector, the aurora and other shared pictures. `app/kit.js`: streaks, dots and helpers. `app/main.js`: the drawing engine.
- `check-film.py film.mp4`: loudness, black or frozen stretches. `asr.py sound.wav`: writes down the narration with a speech recognizer
  and compares it with the script. It needs sherpa-onnx and its English base Whisper model, which `setup.sh` does not install.

## Random numbers

All are seeded. The photon simulation uses seeds 1, 3, 4, 5 and 6. The sky map uses seed 9, chosen from several so that the random sky matches the
strength and position of the published result. In the pictures, `rng(n)` and `hash(n)` get fixed numbers. The sound uses numpy's generator with seed 1.

## Tested

In a new, empty folder whose path contains a space, after `setup.sh` (with `NO_APT=1`), on the same type of machine that made the film.

| Film frame | Time | SSIM | PSNR | Against the original uncompressed frame |
|---|---|---|---|---|
| 300 | 10.000 s | 0.980 | 45.2 dB | identical file |
| 1500 | 50.000 s | 0.985 | 47.2 dB | identical file |
| 2900 | 96.667 s | 0.983 | 47.0 dB | identical file |
| 3750 | 125.000 s | 0.982 | 43.6 dB | identical file |
| 5500 | 183.333 s | 0.981 | 43.4 dB | identical file |
| 6200 | 206.667 s | 0.957 | 34.7 dB | identical file (thousands of tiny dots, which compression softens) |
| 6850 | 228.333 s | 0.986 | 46.1 dB | identical file |
| 7600 | 253.333 s | 0.985 | 45.0 dB | identical file |

- 61 more frames, one every 130 from start to end, were drawn again just before three captions were corrected (2:59 to 3:51). All 61 files were
  byte for byte the originals. The table above is from after the correction. The code here gives the corrected film directly.
- `REMAKE=1`: the light simulation, the sky map, the whole narration with its timings, the sound mix and the captions are all byte for byte the originals.
- `STEP=encode`, on 90 original pictures: the sound stream is identical to the published film, both from the included sound and when encoded again.

## What can differ

- The encoder command has a bit-rate cap and uses several threads, so x264 gives a slightly different file each run.
- On another processor the 3D drawing, the simulation or the voice model may differ in the last digit, which nobody would see.
- ffmpeg from plain Ubuntu may give slightly different AAC bytes. That is why the film's own compressed sound is included and used unless `REMAKE=1`.
- The published file may carry extra provenance information added on upload, so compare pictures and sound, not file checksums.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None known.

## Not yet tested

- A full rebuild of every frame in one go, and the `apt-get` lines of `setup.sh`, on another machine.
- The download of Node inside `setup.sh`, because this machine already had version 22.
