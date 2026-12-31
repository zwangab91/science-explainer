# Inputs

Everything else in the film (water, waves, beach, people, arrows, CD colours, dots, planets, music, sound effects) is calculated by the code in `src/`. No stock pictures, footage or recordings are used.
The other Python packages are pinned by version in `requirements.txt` and come from PyPI.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| InterDisplay-Light.otf | title, labels, numbers | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `15ffcace125a2efd9cad65b5ca7a9f507e57a1e4d001c07353d3f45ec5e63f0a` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Regular.otf | title, labels, numbers | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `42263268dce7a1217d590dd44675fa624438cc767b3c37e9a149f2a40c406ca0` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | title, labels, numbers | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| pond.exr | pond, banks and trees behind every firefly scene | made for this film by `src/bpond.py` in Blender | `11d6a3be93eb62c60ca223e19b915e0c389c90d36befeb42f16103a24e6a9e19` | made for this film | yes, `plates/` |
| fish.exr | the fish | made for this film by `src/bpond.py` in Blender | `793cef4bc7ab825c9a4c56f47ce0d0bb3685a7e4395e9787e20b719b43811277` | made for this film | yes, `plates/` |
| mirror.exr | lamp, mirror and table | made for this film by `src/bpond.py` in Blender | `1246e65bb0416b4074207b148e167c652e93e6f8da3bb93516b86348a1984890` | made for this film | yes, `plates/` |
| narration.flac | all 35 spoken lines, one after another; `narration-lines.json` holds the length of each | made by `src/tts.py` | `96b05ea2b8bbda944c4fdd2db13ead4d38f8869eb464d93379fae9bfdd607945` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, uncompressed; for listening and comparing | made by `src/audio.py` and the loudness command in `build.sh` | `c5ef5bd2872bd5d051c14684b960bc8c0fcc46ea2d9146b256e0a682b556d806` | made for this film | yes, `audio/` |
| final-mix.m4a | sound stream of the published film, joined by `build.sh` | copied out of the published film | `3b78c0551f8d8ec478c1508f13dd2fd66dbe51c7d61c96297cd8aa7863530215` | made for this film | yes, `audio/` |
| kokoro-v1.0.onnx | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| bpy-5.3.1-cp313-cp313-manylinux_2_28_x86_64.whl | Blender as a Python package, only to draw the three plates again | https://files.pythonhosted.org/packages/7a/ab/b8de75a117ccd13cb5affb61276cbd9bb80bc7009bec7d30ea810f2bc34e/bpy-5.3.1-cp313-cp313-manylinux_2_28_x86_64.whl | `840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177` | GPL 3.0 or later | no, `setup.sh` fetches it |
| uv-0.14.0 (wheel) | fetches Python 3.13.18 and installs the packages | https://files.pythonhosted.org/packages/82/2e/71128f4d8235d7d82560f0c9ab305f26880a2122e4402f464dff7aae14f1/uv-0.14.0-py3-none-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | `db600d1278ae358b79cad74f956e1e147a9d234303dbf67c2749bb9f0446bb66` | MIT or Apache 2.0 | no, `setup.sh` fetches it |
