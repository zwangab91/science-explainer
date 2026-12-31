# Inputs

Everything seen in the film (cat, fur, steel box, apparatus, atom, wall with two openings, dots, sodium clumps) and every note and sound
effect is made by the code in `src/`. No pictures, 3D models, music or sound recordings were taken from elsewhere.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | `278b23535e0c0047aba3e773dc6733320afcc029d045664ee56b6e0d272ec743` | Apache 2.0 | no, `setup.sh` fetches it |
| @fontsource/fraunces 6.0.3 | titles | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz | `e846098bbf59813b2859e50a67d34a7b0b0f46ae31ab37243aab374c4dfe9730` | SIL OFL 1.1 | no, `setup.sh` fetches it (spare copy of the file used below) |
| @fontsource/inter 6.0.2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz | `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0` | SIL OFL 1.1 | no, `setup.sh` fetches it (spare copies below) |
| fraunces-latin-500-normal.woff2 | lettering | folder `files` of the package above | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | yes, `fonts/` (spare copy) |
| inter-latin-500-normal.woff2 | lettering | folder `files` of the package above | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `fonts/` (spare copy) |
| inter-latin-600-normal.woff2 | lettering | folder `files` of the package above | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `fonts/` (spare copy) |
| chrome-headless-shell-linux64.zip, 159.0.8154.112 | draws every picture | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `1fcdddfcd19f5e3e87e5b398a967a8f18496876b3d5dc201237af0f737a52eb5` | made for this film | yes, `audio/` |
| mix-before-limiter.flac | output of `src/audio.py` | this folder | `6481249b0e04eb6c9914d04f145ec3a9681a41dcd805016e92e995b1498acffc` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound | this folder | `3df3611edbfae2401a37cda991ba96cadad7cddd2a72a7241a3bc451df386abd` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `59d79152a171f8ae9177685ee4efc8b0ba4c5034d49dabf74eac4be1e3fba204` | made for this film | yes, `audio/` |
| src/web/a/*.bin | the cat's body and fur, made by `src/cat/cat.py` | this folder | listed in `inputs.sha256` | made for this film | yes |

`src/asr.py` was used only to proofread the narration by transcribing it. The film does not need it. It uses the Python package sherpa-onnx 2.0.4 and the
archive sherpa-onnx-whisper-base.en from the releases of https://github.com/k2-fsa/sherpa-onnx, unpacked in `models/`. `setup.sh` does not fetch these.
