# How to rebuild "Quantum Teleportation"

No video generation model was used. Every picture is drawn by the JavaScript in `src/web/` with three.js. A script opens the page in a
browser without a window, asks for frame 0, 1, 2 and so on, and saves each as a JPEG. ffmpeg joins them.
Alice and Bob are free 3D characters with recorded movements (Microsoft Rocketbox).
The voice is the open Kokoro text-to-speech model reading `src/script.py`. Music and effects are calculated in `src/audio.py`.

## Commands

On Ubuntu 24.04, x86_64:

    bash setup.sh                                        # pinned tools and downloads, each checked by SHA-256
    bash build.sh                                        # makes "Quantum Teleportation.mp4" and "Quantum Teleportation.srt"
    bash test.sh "/path/to/Quantum Teleportation.mp4"    # optional: draws six frames and compares them with a finished film

`REMAKE=1 bash build.sh` also makes the people's textures from the originals, records the narration again and rebuilds the sound.
Without it, the results stored in this package are used. `STEP=prepare`, `sound`, `render` or `encode` runs one step only.
Drawn frames are kept in `src/fr` (about 2.1 GB), so a stopped run carries on where it was.

## What each step does

Times are for 4 cores of an Intel Xeon at 2.1 GHz.

| Step | Command inside build.sh | Writes (in `src/`) | Time |
|---|---|---|---|
| Prepare | copies the Earth pictures; `clouds.py` makes the cloud picture plain grey | `web/tex/` | a few seconds |
| with REMAKE=1 | `people.py`: skin, hair and clothes from the original textures | `web/a/*.jpg`, `*.png` | under a minute, mostly download |
| Sound, with REMAKE=1 | `tts.py`, then `audio.py` | `out/vo.wav`, `web/timeline.json`, `out/mix.wav` | about 2 min |
| Captions | `srt.py` | `out/film.srt` | under 1 s |
| Pictures | `web/render.mjs`, four at a time | `fr/000000.jpg` to `fr/005752.jpg` | about 22 min |
| Encode | the last ffmpeg command | `../Quantum Teleportation.mp4` | about 2.5 min |

The code: `web/film.js` holds the scenes and their timing, `lab.js` the two rooms and the glass balls, `sets.js` the observatory, satellite, planets, diamonds
and quantum computers, `city.js` the city, `people.js` the characters, `util.js` and `kit.js` tools, `main.js` focus blur, glow, colour and lettering.
Each scene takes its start time from `web/timeline.json`, which the voice step writes.

## Random numbers

All are seeded now: `rng(n)` and `hash(n)` in `kit.js` with fixed numbers, and numpy's generator with seed 4 in `audio.py`. The voice gave the same result each time.

The violet haze also depends on the order in which the scenes are drawn, so keep `WORKERS` at 4.

## Tested

In a new folder with a space in its path, after `NO_APT=1 bash setup.sh`.

- **The published film was made with this package**, in that folder: all 5,753 frames drawn by `STEP=render`, then joined by `STEP=encode`. Running the encode step
  a second time gave the same file, byte for byte. Picture stream SHA-256 `b3baf42c...`, sound stream `78322869...`
  (see them with `ffmpeg -i film.mp4 -map 0:v -map 0:a -c copy -f streamhash -`).
- It replaces a first cut, whose two single frames at 159.917 s and 236.458 s had small patches of specks. All 5,753 frames of both cuts were compared. The 1,683 frames that show
  neither room are byte for byte the same, so two separate full drawings agree there. In the others only the fine grain on the walls changed (at most 11 of 255 colour steps), because the
  first cut drew that grain without a fixed seed. It has one now.
- With the seeded grain, five of the six test frames below were drawn a second time by `test.sh` and came out byte for byte the same as in the film's own frames. The sixth is explained under the table.
- `REMAKE=1`: the narration (all lines), its timings, the textures and the sound mix are byte for byte the same as the recordings used in the film, and the compressed sound stream equals the published one
  (SHA-256 `78322869...`). Joining `audio/final-mix.m4a` gives the same stream. The captions are identical.

Six frames against the published mp4 with `test.sh` (the mp4 is compressed and the picture has fine grain, so 1.0 is not expected):

| Film frame | Time | SSIM | PSNR |
|---|---|---|---|
| 200 | 8.333 s | 0.980 | 45.2 dB |
| 1300 | 54.167 s | 0.987 | 43.7 dB |
| 2500 | 104.167 s | 0.984 | 47.1 dB |
| 3300 | 137.500 s | 0.985 | 47.3 dB |
| 4400 | 183.333 s | 0.985 | 47.7 dB |
| 5200 | 216.667 s | 0.984 | 47.0 dB |

Frame 1300 is a little lower because the violet haze in space gets its starting swirl from the scenes drawn before it, and the test skips most of them. In a full run it comes out as in the film.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- Nothing is missing.

## What can differ

- Keep `WORKERS` at 4 for the same haze in space as in the film. Another number may start the swirl elsewhere.
- The encoder chooses its number of threads from the number of cores (6 threads on 4 cores). Another number changes the compressed file slightly, not visibly.
- On another processor the 3D drawing, the voice model or the encoder may differ in the last digit, which nobody would see.
- Another build of ffmpeg compresses the sound slightly differently. That is why the published sound stream is included.
- The published file may carry extra provenance information added on upload, so compare the streams, not the file checksum.
- Five frames (3280, 3327, 3339, 5338, 5645) are drawn first and at a slightly lower JPEG quality, as in the film.
- The film was made with Python 3.13. The packages are pinned, but Python itself is whatever `python3` is on your machine.

## Not yet tested

- The apt step of `setup.sh`, and the download of node, on an empty machine.
- Another type of processor.
- All steps in one single run. Each was run on its own.
- A second full drawing of the room scenes since the grain got its fixed seed (only the test frames were drawn twice).

## Checking the physics

`cd src && ../venv/bin/python checks/phys.py` repeats the quantum calculation for 20,000 random states and prints the figures quoted in the film. The output is stored in `checks/results.txt`.
`checks/spk.py` looks for specks that last one frame in `src/fr`.
