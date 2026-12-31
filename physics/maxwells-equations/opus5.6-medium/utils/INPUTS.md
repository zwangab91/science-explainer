# Inputs

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| `src/fonts/cormorant-garamond-latin-*.ttf` (6 files) | titles, captions, printed page | npm package `@fontsource/cormorant-garamond`, or https://github.com/CatharsisFonts/Cormorant (version 4.001) | see `SHA256SUMS` | SIL OFL 1.1 | yes |
| `src/fonts/inter-*.ttf` (7 files) | labels and numbers | npm package `@fontsource/inter`, or https://github.com/rsms/inter (version 4.001) | see `SHA256SUMS` | SIL OFL 1.1 | yes |
| `src/fonts/dejavu.ttf` | a few symbols | https://github.com/dejavu-fonts/dejavu-fonts (2.37, DejaVuSans.ttf) | see `SHA256SUMS` | Bitstream Vera licence, free to share | yes |
| `src/bl/people/p4.bin`, `p4.png`, `people.json` | the person under the stars | baked from `Male_Adult_02` in https://github.com/microsoft/Microsoft-Rocketbox with `conv.py` and `bake.mjs` (both included, for reference) | see `SHA256SUMS` | MIT, Microsoft | yes |
| `models/kokoro-v1.0.onnx` | narration | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 | no, `setup.sh` fetches it |
| `models/voices-v1.0.bin` | narration (voice af_heart) | same release | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 | no, `setup.sh` fetches it |
| Whisper base.en, int8 | proofreading the narration only | https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models | encoder ef6b936f4c9b1d90a3b68634b60c4ed8576b26172b33c2535ec0e933c9edb823, decoder f7162ad6db2dbef16cfaeaa7f945b9d7dd9c1b8d472f6aca82f2273d185e4d41 | MIT | no, `ASR=1 ./setup.sh` fetches it |

No photographs, stock footage, stock music or sampled sounds are used. The printed page, wood, brass, glass, grass and stars are made by the scripts.
