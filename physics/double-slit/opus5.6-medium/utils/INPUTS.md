# Inputs

Everything else (apparatus, water, electron waves, dots, music, effects) is calculated by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| cormorant-garamond-latin-500-normal.woff2 | title | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `dc618acccd057dd191a8ee5fd66f207faefdeda34cff140769f1625e3231d867` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-600-italic.woff2 | italic lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `30aa7c6b1dcee3df7bba0e044877ed4dc31d9dd2516c10dc4d25b68a09c3a7d2` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-400-normal.woff2 | small lettering | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `fonts/` |
| earth-blue-marble.jpg | Earth by day (1:25 to 1:37) | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `tex/` |
| earth-night.jpg | city lights (1:25 to 1:37) | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `tex/` |
| kokoro-v1.0.onnx | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| sherpa-onnx-whisper-base.en.tar.bz2 | optional check of the voice, not used in the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | `475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542` | MIT (Whisper weights) | no, `checks/check-voice.py` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `47e8b1262211315ce361fba639bb23af5a2a78768f497a57c26b358a772a47b5` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound before the loudness step, made by `src/audio.py` | this folder | `c3697f5b59df4bd985f4425cd88fcb500dbf4ca3bc47f52564cb774b8632fb39` | made for this film | yes, `audio/` |

The two Earth pictures in the working files had the same pixels but different file bytes. The copies here come straight from the npm package.
