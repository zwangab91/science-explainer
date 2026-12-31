# Inputs

Everything else in the film (atoms, lab, balls, darts, stadium, grass, chart, music, sound effects) is made by the code in `src/`.
No photographs, stock footage or downloaded textures are used. Licence texts are in `licenses/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-400-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630` | SIL OFL 1.1 | yes, `src/webfonts/` |
| fraunces-latin-600-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `7d87ec174b20afa4233551d6451f52e50b6e52dcfa7d05d2dbd825e135c197eb` | SIL OFL 1.1 | yes, `src/webfonts/` |
| inter-latin-400-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `src/webfonts/` |
| inter-latin-500-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/webfonts/` |
| LiberationSerif-Regular.ttf | the signs √ and ≈, which the web fonts lack | Ubuntu 24.04 package fonts-liberation 1:2.1.5-3 (project: https://github.com/liberationfonts/liberation-fonts) | `705903ae1382f0150f115d6f10a30f5b2f3d6ade649c474afe6366c39174fb65` | SIL OFL 1.1 | yes, `fonts/` |
| LiberationSerif-Bold.ttf | the signs √ and ≈, which the web fonts lack | Ubuntu 24.04 package fonts-liberation 1:2.1.5-3 (project: https://github.com/liberationfonts/liberation-fonts) | `9e66c25e20868756bf12eb24a520a4552727c9cd108f577f7ae33e3c0110e39c` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | `278b23535e0c0047aba3e773dc6733320afcc029d045664ee56b6e0d272ec743` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Chrome for Testing terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (REMAKE=1) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (REMAKE=1) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `2726f0ed229eb2227785ee09ae8a61e6477a1e03224c2cc73b306fa6ca08edcf` | made for this film | yes, `audio/` |
| final-mix.flac | voice, music and effects, made by `src/audio.py`; the last loudness step is in the encode command | this folder | `4e0632407c6cb2f90b6592ed894de44c4f75ed1e93091b5d13b4b451344bfdef` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `bc237c71bcff5419836b1dde097997ddc07f09a8809b6256db2a81c9a4cc75b7` | made for this film | yes, `audio/` |
