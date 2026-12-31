# Inputs

No pictures, video clips or recorded sounds came from outside. The Sun, waves, nucleus, phone, sea, music and effects are all made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-wght-normal.woff2 | title and large numbers | https://registry.npmjs.org/@fontsource-variable/fraunces/-/fraunces-6.0.3.tgz, folder files | `bbcd950be662f580ab8cc2d1e0108a9cd2a26f6a1e838992cd7e731fe59de09a` | SIL OFL 1.1 | yes, `src/web/` |
| InterDisplay-Medium.otf | labels | Ubuntu 24.04 package fonts-inter (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-SemiBold.otf | the 39-digit number beside the Sun | same package | `12aec2b9f93d2c7a977dad5dac3427516b15e7041b578052b0aba9f9a9b0774f` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | pinned by hash in `src/web/package-lock.json` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | starts the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | pinned by hash in `src/web/package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip, 159.0.8154.112 | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Chromium licences, in the zip | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| sherpa-onnx-whisper-base.en | optional check of the narration, `src/asr.py` | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | not recorded | MIT (Whisper) | no, not needed for the film |
| narration.flac | voice track, made by `src/tts.py` | this folder | `12275d066f2650c0c4031e83779038ea210ad5f896d980d04b8d397db41948a4` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/audio.py` and the loudness step | this folder | `f25e45a5f1ad374e89ad07c7b29c479c65f04fdfde98bbab11ab85593181d640` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `8afa3b2c8ac2ffa8efcbb1ad2fc46ad44fab83ad61cec24445e9ff2497daa781` | made for this film | yes, `audio/` |
| wall.bin, stat.bin, alpha.bin, proton.bin, sim.json | the solved waves, made by `src/phys/sim.py` | this folder | in `inputs.sha256` | made for this film | yes, `src/web/` |
