# Inputs (all included unless marked)
No picture, clip or sound came from a video, image or music generator. Every frame is drawn by the Python code here; the music and effects are computed in `audio.py`.

| File | What | Where from | Licence |
|---|---|---|---|
| `ame.txt` | Atomic Mass Evaluation 2020 table (`mass_excess2020.txt`) | pynucastro 3.2.0, https://pypi.org/project/pynucastro/ , `pynucastro/nucdata/AtomicMassEvaluation/mass_excess2020.txt` (identical file); data by Wang et al., Chinese Physics C 45, 030003 (2021) | BSD-3-Clause (package) |
| `fonts/inter-*.ttf`, `inter-ext.ttf` | Inter | https://rsms.me/inter/ , packaged by https://fontsource.org/fonts/inter | SIL OFL 1.1 |
| `fonts/cormorant-garamond-*.ttf` | Cormorant Garamond | https://fontsource.org/fonts/cormorant-garamond | SIL OFL 1.1 |
| `fonts/dejavu.ttf` | DejaVu Sans | https://dejavu-fonts.github.io/ | DejaVu / Bitstream Vera licence |
| `plate/coal.png` | still of coal, pellet and pencil | made here with Blender by `plate/coal.py`, no outside textures | own work |
| `cache/v_*.npy`, `audio/vo.flac` | recorded narration | made here by `vo.py` | own work |
| `audio/mix.flac` | final sound mix | made here by `audio.py` | own work |
| `cache/fis.npz`, `sim.npz`, `terr.npy` | fission shapes, packed balls, terrain heights | made here by `sim.py`, `fis.py`, `terr.py` | own work |
| not included: `kokoro-v1.0.onnx`, `voices-v1.0.bin` | voice model, needed only to record new lines | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 , sha256 7d5df8ec...36a6c5 and bca610b8...1fbf7d | Apache-2.0 |
| not included: whisper-base.en for sherpa-onnx | speech recognition, used only for a check (`asr.py`) | https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models | MIT |

Full checksums are in `versions.txt`.
