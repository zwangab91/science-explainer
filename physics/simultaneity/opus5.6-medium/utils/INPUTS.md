# Inputs

Everything else in the film (station, train, rain, lightning, light shells, diagrams, spacetime block, music, sound effects) is made by the code in `src/`.
`inputs.sha256` lists the SHA-256 of every shipped input, and `src/rocketbox.sha256` that of every original Rocketbox file.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| People: Female_Adult_01, Male_Adult_17, Male_Adult_08, Female_Adult_07 (FBX and TGA textures) | Maya, Leo, the person on the bench, the person walking by | https://github.com/microsoft/microsoft-rocketbox, commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9, folder Assets/Avatars/Adults | each file in `src/rocketbox.sha256` | MIT | yes, converted, in `src/web/a/` (`src/prepare.py` fetches the originals) |
| Movements: f_idle_neutral_01, m_idle_neutral_01, m_sit_chair_idle_neutral_01, f_walk_neutral | the same four people | same commit, folder Assets/Animations | each file in `src/rocketbox.sha256` | MIT | yes, in `src/web/a/` |
| earth-blue-marble.jpg | globe by day | https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `src/web/a/` |
| earth-night.jpg | globe by night | same package and folder | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `src/web/a/` |
| fraunces-latin-500-normal.woff2 | title and quotes | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-600-normal.woff2 | labels | same package and folder | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | pinned by the sha512 in `src/web/package-lock.json` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | pinned by the sha512 in `src/web/package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip, 159.0.8154.112 | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `2069e48950422c91c2442758960d5b792085dfd753f5e89451af2d86506d23f8` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/audio.py` | this folder | `9fa00765294317424c3fcd3df0b26ac8fff4578d81c5c23c549202d722a5d44c` | made for this film | yes, `audio/` |
| film-sound.m4a | the published film's own compressed sound | this folder | `7cba2a82e549c88ca4c8db05ad4d9f8e0a4bb77a1a3c871b7e61a0fddcafbcd3` | made for this film | yes, `audio/` |
