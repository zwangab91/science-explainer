# Inputs

The film uses no outside pictures, footage, music or data. Everything seen or heard is made by the code in `src/`, with these tools and files.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fonts/spectral-latin-200-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/spectral/-/spectral-6.0.2.tgz, folder files | `1687d77462763789208d606a4c25333e7b27dc29298ed0d44239ca1313111cf3` | SIL OFL 1.1 | yes |
| fonts/spectral-latin-200-italic.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/spectral/-/spectral-6.0.2.tgz, folder files | `7ef803aa95e1c75e635ec6ea60d8d34a3bb4a5be2e151277f08a9dd79ef741fb` | SIL OFL 1.1 | yes |
| fonts/spectral-latin-300-normal.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/spectral/-/spectral-6.0.2.tgz, folder files | `ba2572f5b1eec8cc0661b56af427e925a7e2897f5b936adf74b53237d46959a4` | SIL OFL 1.1 | yes |
| fonts/spectral-latin-300-italic.woff2 | titles and labels | https://registry.npmjs.org/@fontsource/spectral/-/spectral-6.0.2.tgz, folder files | `498427346abaf865a4419fc8164087bb86a372b7c9a11a2730ce6ff1303dfb57` | SIL OFL 1.1 | yes |
| fonts/inter-latin-400-normal.woff2 | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| assets/flake_big.png | snowflake, made by `src/flake.py` | this folder | `733d56ae2afe67c455487c57f1b8bf30e3dac328b7cf0459e5107b769f9e5f9c` | made for this film | yes |
| assets/mag.json | magnet field lines, made by `src/mag.py` | this folder | `53da5a400405d6d92d3bcae641a72cc0d30104349247e5ecb0b0fa5d8536974c` | made for this film | yes |
| assets/sup.json | superconductor field lines, made by `src/phys.py` | this folder | `1e1d5aece9a9ca72f1be1d19240625ddc0fd7fcb640ce86066c5e2a1527a78fb` | made for this film | yes |
| assets/needles.bin | compass needle angles, made by `src/phys.py` | this folder | `9b0adc5352dfe75b873f1acace25b0e5b11346a8786ef0fa0ba3e4ddffb9db50` | made for this film | yes |
| assets/needles.json | size and timing of needles.bin, made by `src/phys.py` | this folder | `7271e4ac82a4cccfc9cb02a8bea6704a4f5d1272166a1d076b04624d5dc873e6` | made for this film | yes |
| audio/narration.flac | voice track, made by `src/voice.py`, `patch_vo.py`, `patch2.py` | this folder | `efa0b83a87f31a02ac674bcc5c23188390f5e4dff3b64b3515ddd8b21f8dfabe` | made for this film | yes |
| audio/final-mix.flac | finished sound, made by `src/music.py` | this folder | `05c247504c112f64f180d1d3cbc9db4d864dedc24d6beab87e76cafd7b7d3acc` | made for this film | yes |
| audio/subtitles.srt | captions, made by `src/srt.py` | this folder | `fbf88937a5fbc3d9f8f2e0e76cf65aa94a3e146b0859775594c3ac1bd4cc5b1e` | made for this film | yes |
