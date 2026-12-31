# Inputs

Everything else in the film (plates, waves, sea, torsion balance, tiny machines, ball, music, sound effects) is made by the code in `src/`.
No photographs, video clips, samples or paid tools were used.

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| instrument-serif-latin-400-normal.woff2 | title, large lettering | https://registry.npmjs.org/@fontsource/instrument-serif/-/instrument-serif-6.0.1.tgz (`189c29b9e8e5b73f921267414b79cd0fe01b8e51170d6956101af54e84bb7f06`), folder files | `5a55045f93edca727a5641d3bc408ef0a181f730d3a69dbd904c5f82ad3edb9b` | SIL OFL 1.1 | yes, `fonts/web/` (spare copy) |
| instrument-serif-latin-400-italic.woff2 | one large caption | same package | `1390fab08978bbb86539e23ee56c5ce352d11527bf5d3e0d6807a3127801ccd0` | SIL OFL 1.1 | yes, `fonts/web/` (spare copy) |
| inter-latin-400-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz (`e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0`), folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `fonts/web/` (spare copy) |
| inter-latin-ext-400-normal.woff2 | small labels | same package | `8f7f48f992e5a00ed5da8170113ddd3319086ca8f927ff17a6bf5373615e6939` | SIL OFL 1.1 | yes, `fonts/web/` (spare copy) |
| LiberationSerif-Regular.ttf | the signs the other fonts lack: π, ħ, µ, ≈, raised 2 and 4 | Ubuntu 24.04 package fonts-liberation 1:2.1.5-3 (project: https://github.com/liberationfonts/liberation-fonts) | `705903ae1382f0150f115d6f10a30f5b2f3d6ade649c474afe6366c39174fb65` | SIL OFL 1.1 | yes, `fonts/system/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts/narr.py` | this folder | `ae2a5620a37e5df8165861de4fa6d7c1706c74748dd1c8c5c7738f57b83c1bde` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/tts/music.py` and the last ffmpeg command of the sound step | this folder | `967eed9c70facec0c9952edb3c540a063819e1dd7234927a226d08bb28c6c1d4` | made for this film | yes, `audio/` |
