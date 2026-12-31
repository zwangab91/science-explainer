# Inputs

Everything else in the film (satellites, clocks, phone, console, circuit board, clean room, city, cars, music, sound effects) is made by the code in `src/`.
Files marked "no" are fetched by `setup.sh`, which checks them.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| ACY2413_2.TXT | the 32 real satellite orbits (GPS week 2413, April 2026) | https://www.nstb.tc.faa.gov/api/archive/ALMANACS/ACY2413_2.TXT | `8bc512476c44c67ddfc61046e95df08d776ed205c5ace134d9520719b26c7123` | US government work (FAA), public domain | yes, `src/phys/` |
| New York relief map, ny.jpg | the map scenes | made by `src/dem.py` from elevation tiles at https://s3.amazonaws.com/elevation-tiles-prod/terrarium/11/{x}/{y}.png (81 tiles around Times Square) and earth-night.jpg below | `0f35c25b1fc8367d0d70f9106de831a1b74a80c4c56f78963a264dad79fc8364` | tiles: Terrain Tiles on AWS, free to use with credit to Mapzen/Tilezen and its sources (https://github.com/tilezen/joerd/blob/master/docs/attribution.md) | yes, `textures/` |
| earth-blue-marble.jpg | Earth by day | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | no |
| earth-night.jpg | Earth by night, city lights on the map | same package, example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | no |
| earth-water.png | shine of the oceans | same package, example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | no |
| clouds.png | clouds | same package, example/clouds | `35c46d8b29651a99e482401f33ed752bf4625837435fb3a89bb0032f72b88a3a` | MIT package; origin of the picture not stated there | no |
| night-sky.png | star background | same package, example/img | `7e1d5e780301e3a33bd79fd3ac414f7a742465f33ae4605abca743d43a3ab983` | MIT package; origin of the picture not stated there | no |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | build/three.module.js `39285d39d35cc2200d6f702a4ecdd72289ee905fdc47efee823b3b254221e25d` | MIT | no |
| Fraunces 600 and 400 | title, formula | npm package @fontsource/fraunces 6.0.3 | in `inputs.sha256` | SIL OFL 1.1 | no |
| Inter 500 and 400 | labels | npm package @fontsource/inter 6.0.2 | in `inputs.sha256` | SIL OFL 1.1 | no |
| LiberationSerif-Regular.ttf | the two signs Δ and √ in the formula, which the Fraunces file lacks | Ubuntu 24.04 package fonts-liberation 2.1.5-3 (project: https://github.com/liberationfonts) | `705903ae1382f0150f115d6f10a30f5b2f3d6ade649c474afe6366c39174fb65` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Chromium licences, inside the zip | no |
| node 22.24.0 | runs the browser script, only if node 22 is missing | https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz | `041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463` | MIT | no |
| narration.flac | voice track, made by `src/tts.py` | this folder | `0dec0d1c2ce4beaef4064ab4f7c178e9df6e030861fb19c78ce541524cd6ca07` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound before compression, made by `src/audio.py` and the last command of the sound step | this folder | `7afbb91c8c2495f0eeba8ae94f1938686a88ac42d99da27a844fc27b76d9eecc` | made for this film | yes, `audio/` |
| final-mix.m4a | the sound stream of the published film, copied out unchanged | this folder | `0ca6f951b3aef404f348b5f6ec6a1e24f4838fb73230d940a26bc0be944776cf` | made for this film | yes, `audio/` |
