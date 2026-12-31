# Inputs

Everything else (nuclei, mirror, clocks, orrery, spinning top, coils, medals, music, sound effects) is made by the code in `src/`. No photos, stock footage or recorded sounds are used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| cormorant-garamond-latin-400-italic.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `68ae5f35af83c08b10c2e1786b782121ed1051da9404a452f93964125b4563f9` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-400-normal.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `37a031942ce32a6095b862247961a16b4c8f70db5926adf6df8421895cfeaafe` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-500-italic.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `f68d6dac26b0f8607e4d88fbbb0dff49a6c66062ea3c630e178bca1dfb5f5a45` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-500-normal.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `dc618acccd057dd191a8ee5fd66f207faefdeda34cff140769f1625e3231d867` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-600-italic.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `30aa7c6b1dcee3df7bba0e044877ed4dc31d9dd2516c10dc4d25b68a09c3a7d2` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-600-normal.woff2 | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files | `b31e87524dd4624990762f7d701c5b27d03259ba146043df20cf97c902bfaae4` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-greek-400-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `000f2ed70e577d37d344114056b488fa248f8b4d2c481c483b9b681cb270cf4e` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-greek-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `3d948e42f8ea852b3ba7b9d2b90baf66ff3df10e96e4b8d81af2e39f91163ba0` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-greek-600-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0bf4dd752c02e8aa25b7178171c0bbe0a0fca94dda14b62e26261ee91cb56564` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-400-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-600-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | yes, `src/fonts/` |
| Inter-Regular.otf | the ✓ sign, which the web font lacks | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Medium.otf | spare for the same purpose | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-SemiBold.otf | spare for the same purpose | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` | SIL OFL 1.1 | yes, `fonts/` |
| LiberationSerif-Regular.ttf | the ≈ sign | Ubuntu 24.04 package fonts-liberation (project: https://github.com/liberationfonts) | `705903ae1382f0150f115d6f10a30f5b2f3d6ade649c474afe6366c39174fb65` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | checked by npm against `src/package-lock.json` | MIT | no, `setup.sh` fetches it |
| puppeteer-core 26.3.0 | runs Chrome | https://registry.npmjs.org/puppeteer-core/-/puppeteer-core-26.3.0.tgz | checked by npm against `src/package-lock.json` | Apache 2.0 | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/vo.py` | this folder | `379ee85e36f4d77d2641c51ae38522969bd1a210b0b242ebe9f9c2ca4d91fea9` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/score.py` and ffmpeg loudnorm | this folder | `d6f6b9b8981a9b6a58aac3879c4c33225f55523a9ba1fcef9ea51adf50c883ae` | made for this film | yes, `audio/` |
| captions.srt | captions, made by `src/captions.py` | this folder | `a28d3afe8f0357bf0299daadc9e31f7a67c8b6ba38a4493db879c8bcaf690669` | made for this film | yes, `audio/` |
