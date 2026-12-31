# Inputs

Everything else in the film (black holes, stars, galaxies, space fabric, bead ring, figure, LIGO buildings, laser, music, effects) is made by the code in `src/`.
Checksums of all included files are also in `inputs.sha256`, which `setup.sh` checks.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fig1-observed-H.txt | measured signal, Hanford | https://github.com/gwastro/gw150914_investigation at commit 5bc81931d4db500a238af0113ac1d8e913abbfc7 | `3ce5475160fd6b39c41205c2055bfaf4e507981721a2eb4c5df0c99e2fa48d94` | CC BY-SA 3.0 US (Nielsen, Nitz, Capano, Brown 2019, arXiv:1811.04071; data from LIGO) | yes, `data/`, unchanged |
| fig1-observed-L.txt | measured signal, Livingston | https://github.com/gwastro/gw150914_investigation at commit 5bc81931d4db500a238af0113ac1d8e913abbfc7 | `dc41302512f3e28336680030a255cc1f4fb3ec43ea5267cc044c9015051ecd85` | CC BY-SA 3.0 US (Nielsen, Nitz, Capano, Brown 2019, arXiv:1811.04071; data from LIGO) | yes, `data/`, unchanged |
| fig1-waveform-H.txt | predicted waveform; also the sound of the signal | https://github.com/gwastro/gw150914_investigation at commit 5bc81931d4db500a238af0113ac1d8e913abbfc7 | `720a2ae7d4d0cfbe3af29ed42d1450ec8f312e4ec15e7fd1df80d5a3ca134c97` | CC BY-SA 3.0 US (Nielsen, Nitz, Capano, Brown 2019, arXiv:1811.04071; data from LIGO) | yes, `data/`, unchanged |
| earth-blue-marble.jpg | Earth by day | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `textures/` |
| earth-night.jpg | city lights | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `textures/` |
| earth-water.png | loaded with the Earth | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | yes, `textures/` |
| InterDisplay-Light.otf | title and labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `15ffcace125a2efd9cad65b5ca7a9f507e57a1e4d001c07353d3f45ec5e63f0a` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Regular.otf | title and labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `42263268dce7a1217d590dd44675fa624438cc767b3c37e9a149f2a40c406ca0` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-ExtraLight.otf | title and labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `d0080372a37205bdd6685dfcd114f83cdcea50e8cb757a5f214c575770deda9a` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| bpy 5.3.1 (Blender) | LIGO site and laser pictures | https://pypi.org/project/bpy/5.3.1/ , file bpy-5.3.1-cp313-cp313-manylinux_2_28_x86_64.whl | `840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177` | GPL 3 | no, `setup.sh` fetches it |

Made for this film and included, so that nothing has to be remade:

| Files | What they are | Made by |
|---|---|---|
| `audio/voice/*.flac` | the 48 narration lines | `src/tts.py` |
| `audio/final-mix.flac` | the finished sound | `src/audio.py`, then the loudness step in `build.sh` |
| `plates/siteA.exr`, `siteB.exr` | the two LIGO site pictures | `src/bl.py site` |
| `plates/base_*.exr`, `beam_*.exr`, `out_10.exr` | the laser set at 11 mirror positions, and its light | `src/bl.py optic` |
| `cache/fig2.npy` | points on the glowing human figure | `src/shots1.py` |
