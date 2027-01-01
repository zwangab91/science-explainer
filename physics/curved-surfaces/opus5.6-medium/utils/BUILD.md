# Rebuilding "Curved Surfaces"

    bash setup.sh      # tools (NO_APT=1, NO_VOICE=1 to skip parts)
    bash build.sh      # film in out/film.mp4, captions in src/out/film.srt
    bash test.sh "Curved Surfaces.mp4"     # six frames against the published film

| Step | Program | Time on 4 cores |
|---|---|---|
| Voice (only with REMAKE=1; otherwise the recorded narration is used) | src/vo.py, text in src/script.py | 3 min |
| Pizza motion (only with REMAKE=1) | src/gsim.py A and B, solver src/shell.cpp, set-up src/pizza_sim.py, test of its bending src/bending_check.py | 3 min |
| Checks of the geometry | src/verify.py, areas in src/world.py | 1 min |
| Music, effects, mix | src/audio.py | 0.5 min |
| Captions | src/srt.py | seconds |
| Pictures, 2-second pieces, 4 processes | src/render.py, scenes src/scenes.py, tools src/eng.py, slice src/pizza.py, path tracer src/rt.cpp | about 3 hours |
| Join, and add the published sound (with REMAKE=1: the new mix, set to -14.5 LUFS) | src/finish.sh | seconds |

Pictures are 1440 by 810 with 4 samples a pixel, cleaned with Open Image Denoise and enlarged to 1920 by 1080. Labels are drawn at full size.
Render can be stopped and started again: finished pieces stay in seg/.

**Random numbers.** Every texture and the sound use fixed seeds in the code. The path tracer's noise depends only on the pixel and sample number, so it is the same every time.

**What can differ.** The C++ programs are compiled for the processor at hand, and another processor or Embree version may round differently: small differences in grain. The voice can differ slightly on another processor, which is why the recording is included.

**Known gaps.** No file is missing. The pizza simulation has a flaw.

**Flaw in the pizza simulation.** The program bends the sheet at the folds between triangles, which is inaccurate on this mesh: 31% too stiff along the slice, 32% too soft across it, about three times too stiff in twist (`cd src; ../venv/bin/python bending_check.py`). The code is left as it was so that the film comes out the same. Its inputs (5 mm, 1.1 MPa) do not describe the slice on screen: a correct sheet with those values hangs 13.9 cm flat and 4.5 cm curled, not 12.3 and 1.3 cm. The shapes drawn fit a slice of the same weight with a base 2.5 mm thick and a stiffness of 11 MPa. Do not reuse src/shell.cpp where the numbers matter.

**Not yet tested.** A complete rebuild from this package on another machine. Simulation B was not repeated from the package (same program as A). Installing the system packages with apt and downloading the voice model were not repeated.

## Tested
Unpacked into a new folder with a space in its path, on the computer that made the film (Intel Xeon 2.10 GHz, 4 cores). Python packages were installed fresh by setup.sh; system packages and the voice model were already there.

Six frames against the published mp4: 6.2 s SSIM 0.9924, 49.2 s 0.9936, 87.5 s 0.9917, 152.1 s 0.9938, 191.7 s 0.9901, 260.0 s 0.9869 (PSNR 39.4 to 43.7 dB).
First narration sentence spoken again: identical. Music and mix: identical. Captions: identical. Pizza simulation A: identical.
Join step run on the original picture pieces, with the supplied sound and with the sound encoded again: identical picture and sound streams both ways.

