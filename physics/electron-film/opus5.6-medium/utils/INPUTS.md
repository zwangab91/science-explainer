# Inputs

The film uses no photographs, textures, 3D models or recorded sounds. Every picture and sound apart from the lettering and the voice is calculated by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| InstrumentSerif.ttf | title, rules, large words | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/instrumentserif/InstrumentSerif-Regular.ttf | `498efd461f6ddfcb7a111bf9a565709d2085d48201d501ead960d93e84ffbb88` | SIL OFL 1.1 | yes, `fonts/` |
| InstrumentSerif-I.ttf | large words in italics | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/instrumentserif/InstrumentSerif-Italic.ttf | `08939b8bdf534afec24ae0ef5e03f948940cd9a8fe08e7fecbad040e62327385` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Medium.otf | small captions | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Light.otf | light captions | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `15ffcace125a2efd9cad65b5ca7a9f507e57a1e4d001c07353d3f45ec5e63f0a` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/mkvo.py` | this folder | `3127d9f0e4afd4bc4866da49f350b08afaa33cb2bd59ce01b90d5f1578ff46df` | made for this film | yes, `audio/` |
| final-mix.flac | sound of the finished film, title included, for reference (decoded from the film; the build calculates its own) | this folder | `7f3994eaee52f489bf6bdd9594473e0a50fa025239a6d81af8d271575d73ab8b` | made for this film | yes, `audio/` |
| subtitles.srt | captions of the finished film, for reference | this folder | `113b976599cace35bc863110b103d6590964b50ed1da1ebe1346304c03a7aa9a` | made for this film | yes, `audio/` |
| trip.npy | energy of two hydrogen atoms with matching spins, made by `src/fci.py` | this folder | `6b00d8d790a27477a9a08d7d9058a01ad148248b38f0e4baebc70dcc30cac955` | made for this film | yes, `data/` |
