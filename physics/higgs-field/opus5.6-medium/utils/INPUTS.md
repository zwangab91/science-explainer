# Inputs

Everything else in the film (fields, bead lines, proton, atoms, chart, music, sound effects) is made by the code in `src/`. The apple, table and scale are modelled in Blender by `src/stills/apple.py`, with no outside pictures or models. The chart's measured values are typed into `src/web/main.js` (`DAT`), from CMS, Nature 607, 60 (2022), arXiv:2207.00043.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-400-normal.woff2 | titles | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| fraunces-latin-600-normal.woff2 | loaded with the page | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `7d87ec174b20afa4233551d6451f52e50b6e52dcfa7d05d2dbd825e135c197eb` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| fraunces-latin-400-italic.woff2 | loaded with the page | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `cdda7cba3d213e89f63eca81c86aa68af334a4707c133ae76a332a61e66ef1d2` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-400-normal.woff2 | labels and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-500-normal.woff2 | labels and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-600-normal.woff2 | labels and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| table.png | the empty table, made by `src/stills/apple.py` | this folder | `1eb3ccc655fa3cb48467df4791a8fc4d6feeb87391fd87d5a27841d2e4fa8b56` | made for this film | yes, `src/web/pl/` |
| both.png | the apple on the table, same script | this folder | `a4f58abd33ead2f851c8ef8630121f82ceebda09cd35f6e834ef2f9fe530010f` | made for this film | yes, `src/web/pl/` |
| cut.png | the apple alone, same script | this folder | `14530b5ff3bc10e86bad8aa2e9b389829793a0c320934a94ac65db7a45fd81d1` | made for this film | yes, `src/web/pl/` |
| scale.png | the apple on the kitchen scale, same script | this folder | `a7aa4a9e5b5d9f38f70c6049af1766756d59ec15d52f0b979c4230913ecb1da7` | made for this film | yes, `src/web/pl/` |
| ratio.jpg | the shadow of the apple, made by `src/stills/ratio.py` | this folder | `a6c8b00000d6fd8301cbd8889611da267973e366f670e692bb4331b759ed9c05` | made for this film | yes, `src/web/pl/` |
| narration.flac | voice track, made by `src/sound/tts.py` and `fix20.py` | this folder | `9d351528a6ce8cd0936469fee8ad6849655b97c8b792e465ca7e985e4f0b77dc` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/sound/audio.py` and the ffmpeg command after it | this folder | `c80d5ea6e3942d998890cc940b03976cfa1a477f733ddf2ddb6ae111be89380f` | made for this film | yes, `audio/` |
| final-mix.m4a | the published film's own compressed sound | this folder | `a98177410fe69a63a7db1839b1be103a100cf4021f85ce9ed7d165db7b8f33b9` | made for this film | yes, `audio/` |
| captions.srt | captions, made by `src/sound/srt.py` | this folder | `f769966d32cde6fecfd1cf78e628d71bea07138f9e03aa27f53dea18e96b2f2a` | made for this film | yes, `audio/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | checked by `package-lock.json` (SHA-512) | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | opens the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | checked by `package-lock.json` (SHA-512) | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| bpy 5.3.1 wheel (Python 3.13, x86_64) | Blender pictures (STILLS=1) | https://pypi.org/project/bpy/5.3.1/ | `840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177` | GPL | no, `setup.sh` fetches it |
