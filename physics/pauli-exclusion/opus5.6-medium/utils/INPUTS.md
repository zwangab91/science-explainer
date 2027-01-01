# Inputs

Everything else in the film (ring, atoms, seats, waves, stars, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth-blue-marble.jpg | the Earth beside the dead star | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `src/textures/` |
| inter400.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-400-normal.woff2, unpacked to TTF with fontTools | `5c4dafe2b2d7c4fe5bc41eaa84beb0c4036d5a3fa450442cc39c29b9422ad0e8` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter500.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-500-normal.woff2, unpacked to TTF with fontTools | `5db4dc9d91c795228859e7a35514e271c528d8b22ba119d240ad39ee42c13161` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter600.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-600-normal.woff2, unpacked to TTF with fontTools | `632c7cb2718dc07642e5047fa9fa6d119cea2e9489c13650cebc596ae6a1bcb0` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter700.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-700-normal.woff2, unpacked to TTF with fontTools | `afaa6ac7cda7babfd75ab64a22fadb6aa811959f23871d6d925f42be25d271c8` | SIL OFL 1.1 | yes, `src/fonts/` |
| fraunces300.ttf | title and headings (only 400 is drawn) | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, files/fraunces-latin-300-normal.woff2, unpacked to TTF with fontTools | `b3066befc0e30b84cf5f2d3433a7ea0a49ab56da89a5a9aca1587f1284eb7fef` | SIL OFL 1.1 | yes, `src/fonts/` |
| fraunces400.ttf | title and headings (only 400 is drawn) | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, files/fraunces-latin-400-normal.woff2, unpacked to TTF with fontTools | `d5b502b02bacf8c3b55443debfe4fb55c9b15bbe5ba90ec008ed42c5f547b6a8` | SIL OFL 1.1 | yes, `src/fonts/` |
| fraunces600.ttf | title and headings (only 400 is drawn) | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, files/fraunces-latin-600-normal.woff2, unpacked to TTF with fontTools | `83022f57174679c02e0a489a56af4a7bf7153100e8871e201cb457a569c4ef60` | SIL OFL 1.1 | yes, `src/fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| pyoidn 2.5.1.0 | cleans the noise from the ring pictures (Intel Open Image Denoise 2.5.1) | https://pypi.org/project/pyoidn/2.5.1.0/ | checked by pip | Open Image Denoise is Apache 2.0 | no, `setup.sh` fetches it |
| atoms.npz | electron clouds of 86 atoms, made by `src/pre.py` | this folder | `5f38edb6ecdb948e16a05eabf154336bac8260e072e7c985297331eaa8bf99c3` | made for this film | yes, `src/` |
| narration/*.flac | the 33 spoken lines, made by `src/mkvo.py` | this folder | in `inputs.sha256` | made for this film | yes, `audio/` |
| final-mix.flac | voice, music and effects, made by `src/audio.py` (before the loudness step) | this folder | `0c88f40b5e0fc91a7517488a2fa24c4d619ef39cc61449d570b5a0d235254dd2` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `3b5be5cfd1ea9be7d5b7ad560659b4ef29769646290d4e74dc170b1660f72d43` | made for this film | yes, `audio/` |
