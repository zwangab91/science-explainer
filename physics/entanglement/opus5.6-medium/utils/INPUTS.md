# Inputs

Everything else in the film (Alice and Bob, forest, lunar ground, detectors, city, charts, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth-blue-marble.jpg | Earth by day | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `src/tex/` |
| earth-night.jpg | Earth by night | same package, example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `src/tex/` |
| earth-water.png | shine of the oceans | same package, example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | yes, `src/tex/` |
| clouds.png | clouds of the Earth | same package, example/clouds | `35c46d8b29651a99e482401f33ed752bf4625837435fb3a89bb0032f72b88a3a` | MIT package; origin of the picture not stated there | no, `setup.sh` fetches it |
| moon.jpg | the Moon | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/planets/moon_1024.jpg | `fcb0f1f5548e6e18d40063dd55c6aacd3daedf2407b181dab85b61e22bf9fe57` | three.js repository is MIT; origin of the picture not checked | no, `setup.sh` fetches it |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | pinned in `src/package-lock.json` | MIT | no, `setup.sh` fetches it |
| fraunces-latin-600-normal.woff2 | lettering | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `7d87ec174b20afa4233551d6451f52e50b6e52dcfa7d05d2dbd825e135c197eb` | SIL OFL 1.1 | yes, `fonts/` (spare copy; the page loads it from the npm package) |
| fraunces-latin-400-italic.woff2 | lettering | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `cdda7cba3d213e89f63eca81c86aa68af334a4707c133ae76a332a61e66ef1d2` | SIL OFL 1.1 | yes, `fonts/` (spare copy; the page loads it from the npm package) |
| inter-latin-400-normal.woff2 | lettering | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `fonts/` (spare copy; the page loads it from the npm package) |
| inter-latin-600-normal.woff2 | lettering | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `fonts/` (spare copy; the page loads it from the npm package) |
| inter-latin-700-normal.woff2 | lettering | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `cb93c65d81cf7b6e65497772caad112d6ff9148e77e964e74b07c958bb040d98` | SIL OFL 1.1 | yes, `fonts/` (spare copy; the page loads it from the npm package) |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/narr.py` | this folder | `35be49f1e92b942bc0783d0f9d887e54c9ac95ae2852da1931da3a1b4ae10ffb` | made for this film | yes, `audio/` |
| mix.flac | sound before the final gain and limiter, made by `src/audio.py` | this folder | `bc008aeb186f8e18d5c2f64a3230b4d30733fb020d49bbd3d1584fec041a5acd` | made for this film | yes, `audio/` |
