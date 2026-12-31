# Inputs

Everything else in the film (tube, sea, atoms, coins, vending machine, apple, heater, DNA, graph, music, effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| wood.jpg | table top | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg | `3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802` | three.js repository is MIT; origin of the picture not checked | no, `setup.sh` fetches it |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | checked by `src/package-lock.json` | MIT | no, `setup.sh` fetches it |
| playwright-core 1.66.1 | starts the browser | https://registry.npmjs.org/playwright-core/-/playwright-core-1.66.1.tgz | checked by `src/package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| Inter-Bold.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `00fd6f4691ee8884a33b46bf45851b341927c37c30064f558e1befb242971c49` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Regular.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-SemiBold.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Bold.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `4253eed76d9014a469d7449934e54250497ee007f4d58dab4ddefe9f759b1970` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-SemiBold.otf | lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `12aec2b9f93d2c7a977dad5dac3427516b15e7041b578052b0aba9f9a9b0774f` | SIL OFL 1.1 | yes, `fonts/` |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| node-v22.24.0-linux-x64.tar.gz | runs the scripts, if node 22 is missing | https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz | `041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463` | MIT and others | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `86e9cbda3342970eca06b0d4c2505c53a9ca69c4a960f37c9f5aebe1e174c1f7` | made for this film | yes, `audio/` |
| final-mix.flac | sound mix, made by `src/audio.py`, before the loudness step | this folder | `d39501ccbdb1ffcfb54b764cd0117120ee1e4db52cfa223e397f71327d939f34` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `8538e98fd88fd97f3813a07f16ca925fae012c2db2406655f0e1a4f25d27a62b` | made for this film | yes, `audio/` |
