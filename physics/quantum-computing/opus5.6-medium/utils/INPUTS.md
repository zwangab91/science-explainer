# Inputs

No pictures, textures, 3D models, recordings or stock music are used. Everything on screen and in the sound is made by the code in `src/`, from these items.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-500-normal.woff2 | title, large labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-500-normal.woff2 | labels, numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| inter-latin-600-normal.woff2 | labels, numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `src/web/fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | checked by npm against the SHA-512 in `src/web/package-lock.json` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | drives the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | same | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip, version 159.0.8154.112 | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| node-v22.24.0-linux-x64.tar.gz | runs the drawing script, if node 22 is missing | https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz | `041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463` | MIT | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| sherpa-onnx-whisper-base.en.tar.bz2 | optional check of the narration only | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | `475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542` | MIT (Whisper) | no, `WITH_CHECK=1 bash setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | see `inputs.sha256` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/audio.py` and the ffmpeg line after it | this folder | see `inputs.sha256` | made for this film | yes, `audio/` |
| film-sound.m4a | compressed sound of the published film, copied out of the mp4 | this folder | see `inputs.sha256` | made for this film | yes, `audio/` |
| captions.srt | captions of the published film, made by `src/srt.py` | this folder | see `inputs.sha256` | made for this film | yes, `audio/` |
| phys.json, timeline.json, n2048.txt | stored results of `phys.py`, `tts.py` and `prime.py` | this folder | remade byte for byte in the test | made for this film | yes, `src/web/` |

Licence texts are in `licenses/`. Scientific sources are in `sources-and-accuracy.md`.
