# Inputs

Everything else in the film (atoms, box, title, hen, wheat field, Sun, gas cloud, maps, music, sound effects) is made by the code in `src/`.
No video, picture or music generator was used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| wood.jpg | bench under the egg | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg | `3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802` | three.js repository is MIT; origin of the picture not checked | no, `setup.sh` fetches it |
| fraunces-latin-400-normal.woff2 | titles, numbers and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630` | SIL OFL 1.1 | no, `npm ci` fetches it |
| fraunces-latin-300-italic.woff2 | titles, numbers and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `2e75a31f73baa1f16d7bac1f5691860bb3e2840627e11193c955cbf2086ce5f6` | SIL OFL 1.1 | no, `npm ci` fetches it |
| inter-latin-400-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | no, `npm ci` fetches it |
| inter-latin-600-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | no, `npm ci` fetches it |
| Inter-Regular.otf | the play arrows ◀ ▶, which the web fonts lack | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| LiberationSerif-Regular.ttf | not seen in the film, but the browser needs it as its default font to pick the same arrow | Ubuntu 24.04 package fonts-liberation 2.1.5-3 (project: https://github.com/liberationfonts/liberation-fonts) | `705903ae1382f0150f115d6f10a30f5b2f3d6ade649c474afe6366c39174fb65` | SIL OFL 1.1 | yes, `fonts/` |
| LiberationSerif-Bold.ttf | not seen in the film, but the browser needs it as its default font to pick the same arrow | Ubuntu 24.04 package fonts-liberation 2.1.5-3 (project: https://github.com/liberationfonts/liberation-fonts) | `9e66c25e20868756bf12eb24a520a4552727c9cd108f577f7ae33e3c0110e39c` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `in package-lock.json (SHA-512)` | MIT | no, `npm ci` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| bpy 5.3.1 | Blender, draws the egg | https://pypi.org/project/bpy/5.3.1/ | `pinned by version` | GPL | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/film/tts.py` | this folder | `4c61cbb79fbb3963c222c77e1677851131170ec8ce7230ede3917ba9cae6f71f` | made for this film | yes, `audio/` |
| final-mix.flac | music, effects and voice, made by `src/film/audio.py` (before the last gain and limiter) | this folder | `d58ed86877e9c30b78528523afe688e4c105d5a80834d99f2fe4d55b28c6634f` | made for this film | yes, `audio/` |
| final-mix.m4a | the published film's sound, copied out of it | this folder | `656c7a380d5b90fee562895053d17ddfc4be9de49ca0c63b199517d99ab59e01` | made for this film | yes, `audio/` |
| blender-frames/0000.jpg to 0152.jpg | the egg, made by `src/egg/` | this folder | `one line each in inputs.sha256` | made for this film | yes, `data/` |
| gas100.npz, gas4.npz | atoms in a box, made by `src/gas/gas.py` | this folder | `in inputs.sha256` | made for this film | yes, `data/` |
| arrows.json | arrows on the broken egg, made by `src/film/export.py 74` | this folder | `in inputs.sha256` | made for this film | yes, `data/` |
| egg-simulation.bin.xz | the recorded egg simulation (optional, see BUILD.md) | next to source.tar.gz | `b28d5871a3bf14957d32be2c852211861a255b28c356b77396616d8b5819dbc8` | made for this film | separate file, 74 MB |
