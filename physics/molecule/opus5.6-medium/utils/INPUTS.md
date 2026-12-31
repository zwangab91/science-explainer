# Inputs

Everything seen and heard in the film is made by the code in `src/`. Only the letters and the voice model come from outside.
No photographs, 3D models, sound recordings or video generation models were used.

## From outside

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| f300.ttf (Figtree Light) | titles and labels | https://registry.npmjs.org/@fontsource/figtree/-/figtree-6.0.1.tgz, `files/figtree-latin-300-normal.woff2`, converted to TTF with fontTools | `a38592a28ba95226452849aa5159427e69f2bf75a15c3ff55a3861ec845c7d08` | SIL OFL 1.1 | yes, `tex/` |
| f500.ttf (Figtree Medium) | titles and labels | same package, `figtree-latin-500-normal.woff2` | `dbefca0de7c9cb670b219615f8e3db307849c434a2a55aac1d89fc4aa7b03629` | SIL OFL 1.1 | yes, `tex/` |
| f700.ttf (Figtree Bold) | titles and labels | same package, `figtree-latin-700-normal.woff2` | `3c2c05ff468afc41a7a71f97f4e9f350f63c892ae184e728a0f5a8b2bc280249` | SIL OFL 1.1 | yes, `tex/` |
| kokoro-v1.0.onnx | narration, voice af_heart | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration, voice af_heart | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |

The downloaded npm package has SHA-256 `acfd15750e88463c2d3e86e7ef496f32d6112446d55386043070655150a9a74b`. A font converted again has another
checksum, because the converter writes the date into the file. Python packages (all from PyPI) are listed with exact versions in
`requirements.txt` and `requirements-remake.txt`.

## Made for this film, stored because they are slow or impossible to remake exactly

| File | What it is | Made by | SHA-256 | Included |
|---|---|---|---|---|
| sim/liquid_film.traj | motion of 1,769 water molecules at 90 °C | src/liquid.py, liquid2.py, undrift.py, traj.py | `f7a9222d984b19af6faf2d05792f3d199eb902b42c4ed998fab8c7b5cfa2de8c` | yes, in motion.tar (two parts) |
| sim/ice.traj | motion of ice at -23 °C with 7 arriving molecules | src/ice.py, traj.py | `9847a94452dc52e52b6d812821e30ad4f9c1352686c8aa456907db7f0dfe35a6` | yes, in motion.tar (two parts) |
| sim/gas.traj | motion of 555 air and water molecules | src/gas.py, traj.py | `3d25cec627782c8f3e91fe9899f1271d43dfa287421f80b74447e1a875282a63` | yes, in motion.tar (two parts) |
| sim/ice_box.npy | size of the ice block | src/ice.py | `c0baa5c257cbe5dbd0f06e605fb3554dc0eda3452c033d50ffa21bba19aa4928` | yes |
| sim/gas_kind.npy | which gas molecule is which | src/gas.py | `f6cfa23c49aa04710569b45609071060b96e3545b10c0329ddf102df6a1e25d2` | yes |
| still/cup1.png | Blender picture, view magnified 1 times | src/cup.py | `9a1ba1451dbe8cf396067f8b705d7610332d33bb0d4c1b81eb00497353037a3b` | yes |
| still/cup4.png | Blender picture, view magnified 4 times | src/cup.py | `07ee853eaa89394859e7d60a8a82ccea979fb33267802a5c1c823633c8c61be9` | yes |
| still/cup16.png | Blender picture, view magnified 16 times | src/cup.py | `16050b666b5bd737d6f5f9b648da2c5b13b08e4d0593da986ceae40e0419ae82` | yes |
| still/cup64.png | Blender picture, view magnified 64 times | src/cup.py | `0958ed11d931f736b861a89dd04c0d3e7a72933cb35873c7a86ef87014b07f07` | yes |
| still/frost1.png | Blender picture, view magnified 1 times | src/cup.py | `f4cc8f78a017518db5f72aaea5c9170470f464205c1be2b8bdd47cf8da7319ad` | yes |
| still/frost4.png | Blender picture, view magnified 4 times | src/cup.py | `86302f94ac52b5c6da32b2ac71949079fe534a70fda420b0b81068c4a8428e75` | yes |
| still/frost16.png | Blender picture, view magnified 16 times | src/cup.py | `72931a248bfc9043a4a9cf8b0f4204c59c4c50d8f4d81185abacd64525e1f4cd` | yes |
| tex/frost.png | frosted window pane | src/frosttex.py | `cc0628565d2bb3de66c54d01e2dc56f560ca1da80dc613747a94f8fe96de5c81` | yes |
| tex/frost2.png | neighbouring panes | src/frosttex.py | `6a654749e4bf9d9a94b77a2ad24470d6fccd473ffe1239135269f9ea21614ac9` | yes |
| audio/narration.flac | finished narration | src/voice.py, revoice.py | `63dfab16b2240542d26bb154a587698641852d312efce828564a9d9b08fb3eb8` | yes |
| audio/final-mix.flac | finished sound | src/audio.py and ffmpeg | `53ab0ca0026fb96e5aadb6c237a8cb9a284fa954c14fa49cf996489d3f03a749` | yes |
| audio/cues.json | start and end of every sentence | src/voice.py, revoice.py | `022eb9199581ad4ced5f2a78f0dc7701be9506dd5ef84dff8ffe3a0a35d4b730` | yes |

The physical constants of the simulations are written out in the code: water TIP4P/2005 (Abascal and Vega, J. Chem. Phys. 123, 234505, 2005),
ice TIP4P/Ice (Abascal et al., J. Chem. Phys. 122, 234511, 2005), nitrogen and oxygen as rigid two-site Lennard-Jones molecules.
The snowflakes follow the cellular automaton of Reiter (Chaos, Solitons & Fractals 23, 1111, 2005).
