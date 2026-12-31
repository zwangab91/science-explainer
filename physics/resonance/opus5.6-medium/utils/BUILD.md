# Rebuilding "Resonance"

No video-generation model is used. Blender (Cycles) renders the sets as still "plates", `film.py` moves and combines them from solved physics and adds the graphics, `audio.py` synthesises music and effects, and Kokoro (an open text-to-speech model) reads the script.

Machine used: Ubuntu 24.04, Python 3.13, 4 CPU cores (Intel Xeon 2.30 GHz), 15 GB memory, no graphics card.

    bash setup.sh          # pinned Python packages, voice model, child model (NO_APT=1, NO_VOICE=1, NO_PEOPLE=1 skip parts)
    bash build.sh          # out/Resonance.mp4 and out/Resonance.srt from the plates and recorded sound in this archive
    REMAKE=1 bash build.sh # the same, but makes narration, plates and sound again from nothing
    bash test.sh Resonance.mp4   # draws eight frames and compares them with a finished film

| Step | Script (in src/) | Makes | Time on 4 cores |
|---|---|---|---|
| Physics numbers quoted in the film (optional) | phys.py, bl/walk.py | printed; saved output in numbers.txt | 10 s |
| Narration | script.py, vo.py | audio/vo.wav, cues.json | 2 min |
| Plates | render_all.sh with bl/*.py | o/ (included in plates/) | about 3.5 hours |
| Music, effects, mix | audio.py | audio/mix.wav | 30 s |
| Film in 2-second pieces | film.py, seg.py | seg/ | about 12 min |
| Join and encode | last lines of build.sh | out/Resonance.mp4 | 3 min |
| Subtitles | srt.py | out/Resonance.srt | 1 s |

Run `python3 film.py st 12.5 60` in src/ for single test frames in st/.
In render_all.sh the shatter asks for 84 pictures, but the film uses only the first 74, and only those are included.

## Random numbers
All seeds are fixed in the code: crowd, meadow, shards (Python and numpy generators), noise in the music, film grain (seeded by frame number) and Cycles (default seed 0).

## What can differ
- Plates made again on another processor type can differ in the last digit, because of the noise reducer.
- The final encode has a bit-rate cap and several threads, so the mp4 is not byte-for-byte the same each time. The pictures look the same.
- The published mp4 may carry an added origin label (metadata), which changes the file but not picture or sound.

## Tested
Unpacked into a new folder whose path has a space, on the machine named above:
- Eight film frames drawn from the package against the published mp4 (6, 33, 76, 107, 163, 188, 201 and 228 s): SSIM 0.973 to 0.979. The difference is the mp4's compression of the film grain.
- Six Blender plates rendered again (pendulum row 300, Tacoma 30, walker 40, crowd 100, parent 8, glass 20): identical, pixel for pixel.
- One narration line spoken again: identical.
- The first cut was corrected after a fact-check: one narration line (0:53) was reworded, with the same length to the sample, so no picture changed. The code and audio here give the corrected cut.
- build.sh from start to finish on the first 6 seconds (FRAMES=144 bash build.sh): works.

## Not yet tested
- A full REMAKE=1 run in one go. Every step of it was run once, separately, to make the film.
- setup.sh on another machine.

Nothing needed to make the film is missing from this package, apart from the public downloads that `setup.sh` fetches.

## What can differ, and notes

- None. The eight walking adults are included as baked poses (inputs/people); the script that baked them from the Rocketbox library belongs to the lasers film.
