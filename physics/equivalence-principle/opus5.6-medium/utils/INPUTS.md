# Inputs

Everything else in the film (car, bear, balloon, rooms, rocket, satellite, landscape, Sun, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth-blue-marble.jpg | Earth's surface | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `src/web/tex/` |
| earth-water.png | shine of the oceans | same package, folder example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | yes, `src/web/tex/` |
| earth-topology.png | relief of the land | same package, folder example/img | `839b12da2e4dd346b256cebae72e10c479a102c8980a22084c41275e4b9a0e12` | MIT package | yes, `src/web/tex/` |
| clouds.png | clouds over the Earth | same package, folder example/clouds | `35c46d8b29651a99e482401f33ed752bf4625837435fb3a89bb0032f72b88a3a` | MIT package; origin of the picture not stated there | yes, `src/web/tex/` |
| wood.jpg | wooden walls and table | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg | `3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802` | MIT repository; origin of the picture not stated there | yes, `src/web/tex/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | checked by `package-lock.json` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | checked by `package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| inter-latin-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| inter-latin-600-normal.woff2 | labels | same package, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| fraunces-latin-500-normal.woff2 | titles | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| node-v22.24.0-linux-x64.tar.gz | runs the drawing script, if node 22 is not installed | https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz | `041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463` | MIT | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `1cf799b260800977a29931767bc209090a3515f3ad7efddfdcd4ceb44d7dc365` | made for this film | yes, `audio/` |
| final-mix.flac | voice, music and effects, made by `src/audio.py`, before the final gain and limiter | this folder | `4b4293c596781b63d3c705c08748534ab41c82842ebe7f25e1a2429cf48c184a` | made for this film | yes, `audio/` |
| final-mix.m4a | the published film's compressed sound | this folder | `374f469105b3a24e71a8167756336e361427254bab3a144c312599b6f65d1a02` | made for this film | yes, `audio/` |
