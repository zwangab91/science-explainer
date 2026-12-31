# Inputs

No outside pictures, textures, videos or recordings are used. The balance, the tea, the paper clip, the Sun, the atoms, the music and the sound effects are all made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-400-italic.woff2 | titles, equations and words on screen | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `cdda7cba3d213e89f63eca81c86aa68af334a4707c133ae76a332a61e66ef1d2` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| fraunces-latin-400-normal.woff2 | titles, equations and words on screen | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| fraunces-latin-600-italic.woff2 | not loaded by the page; kept with its family | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `4db179ea8697786e6a2bb093422c435714a9cc27ebe8e39648e720646d62ff79` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| fraunces-latin-600-normal.woff2 | titles, equations and words on screen | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `7d87ec174b20afa4233551d6451f52e50b6e52dcfa7d05d2dbd825e135c197eb` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-400-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-500-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-600-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | checked by npm against `src/web/package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| Blender 5.3.1 as a Python module (bpy) | the 43 still pictures | https://pypi.org/project/bpy/5.3.1/ | pinned by version | GPL | no, `setup.sh` fetches it |
| clip.jpg, close_+06.000.jpg, wide_+00.000.jpg to wide_+06.600.jpg (43 files) | tea on the balance, paper clip; made by `src/stills/` | this folder | listed in `inputs.sha256` | made for this film | yes, `src/web/pl/` |
| narration.flac | voice track, made by `src/sound/tts.py` | this folder | `05f8e34f0d37e63d4f86a425897ac42d92daff3d7896c73198d51580aa2c02df` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/sound/audio.py` and the last command of the sound step | this folder | `9f611d532de18980962930d9da4dc1a88272c39fd30617614afc910b8f3fb288` | made for this film | yes, `audio/` |
| captions.srt | captions, made by `src/sound/srt.py` | this folder | `b93b0dd941356fe3a4ffc6aa9ebae45594cfdabb968f66b32c8ef4704cc272fc` | made for this film | yes, `audio/` |
