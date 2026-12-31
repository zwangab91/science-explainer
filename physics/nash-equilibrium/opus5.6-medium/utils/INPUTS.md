# Inputs

Everything else in the film (cities, cars, bridges, river, trees, football pitch, lettering, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| InterDisplay-Medium.otf | small captions | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-SemiBold.otf | titles, labels, numbers | same package | `12aec2b9f93d2c7a977dad5dac3427516b15e7041b578052b0aba9f9a9b0774f` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it (npm checks it against `src/package-lock.json`) |
| puppeteer-core 26.3.0 | controls Chrome | https://registry.npmjs.org/puppeteer-core/-/puppeteer-core-26.3.0.tgz | `18f5b7f5574b916b8a88cf5913682ac928a672a119a80063570cb132aba01fb7` | Apache 2.0 | no, `setup.sh` fetches it (same check) |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| sherpa-onnx-whisper-base.en.tar.bz2 | only for `checks/check-narration.py`, not for the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | `475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542` | MIT (Whisper weights) | no, fetch it yourself if wanted |
| narration.flac | voice track, made by `narr.py`, `fix.py`, `narr2.py` | this folder | `3056e58e18bf3731e6bc328e47f27e1bae29034cfc873927c595646559420fd8` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `audio.py` and the loudness command in `build.sh` | this folder | `d204a56904bc024f6cfbe1da71042136bd383cb0beac097099c26fa19e5450ec` | made for this film | yes, `audio/` |
