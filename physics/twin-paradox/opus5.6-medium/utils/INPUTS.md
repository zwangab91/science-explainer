# Inputs

Everything else in the film (people, rocket, cakes, clouds, star, maps, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth-blue-marble.jpg | Earth by day | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `textures/` (spare copy) |
| earth-night.jpg | Earth by night | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `textures/` (spare copy) |
| earth-water.png | shine of the oceans | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | yes, `textures/` (spare copy) |
| night-sky.png | star background | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `7e1d5e780301e3a33bd79fd3ac414f7a742465f33ae4605abca743d43a3ab983` | MIT package; origin of the picture itself not stated there | no, `setup.sh` fetches it |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| fraunces-latin-300-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `e3e7cc0a1ab66b9d2fddbb3327eb102b88658bb690c003723e48ed1218f80068` | SIL OFL 1.1 | yes, `fonts/` |
| fraunces-latin-400-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630` | SIL OFL 1.1 | yes, `fonts/` |
| fraunces-latin-300-italic.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `2e75a31f73baa1f16d7bac1f5691860bb3e2840627e11193c955cbf2086ce5f6` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Regular.otf | small labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-SemiBold.otf | small labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` | SIL OFL 1.1 | yes, `fonts/` |
| JetBrainsMono-Regular.ttf | mileage counters | Ubuntu 24.04 package fonts-jetbrains-mono 2.304+ds-4 (project: https://github.com/JetBrains/JetBrainsMono) | `bb03b32b13f66bb799975d478d3725fbed9101728d46ffda995e87d7847fda2d` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `9e0c6e9ef0e93eabdea1bcd67c42688ceffb48e15f22fec55dc13dfa7c748cb3` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/music.py` and the last command of the sound step | this folder | `5f28fb3fa22cedbcdad12040b738227749b191d6dcae34e4a7391100418a987f` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `00e377caccb334b0b673fe03b72a84a4278b88f85e3b8f3ed456015f4c9f505a` | made for this film | yes, `audio/` |
