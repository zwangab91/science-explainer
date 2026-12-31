# Inputs

No photographs, footage, recorded music or paid services are used. The scenes are drawn by the code in `src/web`. The music and effects are computed in `src/audio.py`.

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| The 63 programs of the 1980 tournament (Fortran) | the city of blocks and all tournament figures | https://github.com/Axelrod-Python/TourExec at commit `498b07394d215ce7d7df5bb7fd3aaa35eeda8317` | fixed by the commit | MIT | no, `SOURCES=1 setup.sh` fetches it. Our results are in `data/sim` |
| Program names and 1980 ranks | `src/sim/names.json` | `strategies.py` in PyPI `axelrod_fortran==0.4.8` | `f4575ab58fdc476a023bd882d6779a74757e3eb5a102ba8544a07fd0f5cab102` (the .whl) | MIT | the extracted list is included |
| Microsoft Rocketbox people: Pilot_Male_01, Military_Male_02, Military_Male_05 and six movement files | officer and soldiers | https://github.com/microsoft/microsoft-rocketbox at commit `0943055db6ec570bcef9f2c8b41c9e5467c808f9` | one line per file in `src/rocketbox.sha256` | MIT, copyright Microsoft | the recolored versions the film uses are in `data/people`. `SOURCES=1 setup.sh` fetches the originals |
| Kokoro voice model `kokoro-v1.0.onnx` | narration | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no (size), setup.sh fetches it |
| Kokoro voices `voices-v1.0.bin` (voice `af_heart`) | narration | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no (size), setup.sh fetches it |
| Chrome for Testing headless shell 159.0.8154.112, Linux x64 | draws the frames | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | see the licence file in the download | no, setup.sh fetches it |
| three.js 0.188.0 | 3D drawing | npm `three@0.188.0` | in `src/web/package-lock.json` | MIT | no, setup.sh fetches it |
| playwright-core 1.66.1 | drives the browser | npm `playwright-core@1.66.1` | in `package-lock.json` | Apache 2.0 | no, setup.sh fetches it |
| Fraunces 500 font | on-screen text | npm `@fontsource/fraunces`, version in `package-lock.json` | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | no, setup.sh fetches it |
| Inter 500 font | on-screen text | npm `@fontsource/inter`, version in `package-lock.json` | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865` | SIL OFL 1.1 | no, setup.sh fetches it |
| Inter 600 font | on-screen text | npm `@fontsource/inter`, version in `package-lock.json` | `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | no, setup.sh fetches it |
| Cormorant Garamond 500 font | on-screen text | npm `@fontsource/cormorant-garamond`, version in `package-lock.json` | `dc618acccd057dd191a8ee5fd66f207faefdeda34cff140769f1625e3231d867` | SIL OFL 1.1 | no, setup.sh fetches it |
| Cormorant Garamond 600 font | on-screen text | npm `@fontsource/cormorant-garamond`, version in `package-lock.json` | `b31e87524dd4624990762f7d701c5b27d03259ba146043df20cf97c902bfaae4` | SIL OFL 1.1 | no, setup.sh fetches it |
| Python packages | simulations, voice, sound | PyPI, versions in `requirements.txt` | not pinned by hash | each package's own | no, setup.sh fetches them |

## Made by this film's code and included

| File | Made by | SHA-256 |
|---|---|---|
| `data/data.json` | src/sim/data.py | `a721ee7793f30c6443cd07ad8275b1226a8d06710499d31195502747a4d50fca` |
| `data/mix.flac` | src/audio.py | `d096c59c55916dfa4fb8c1b4052737bb8d3edfbe1227456464964be63b035001` |
| `data/people/g1.fbx` | src/conv.py | `0f20df55226028524122fc70383aa8fab5d5e9da797436e07d3606245893efc5` |
| `data/people/g1_body_color.jpg` | src/conv.py | `d108d484a8504f14c9a37c94bc581b7b62d69ae20c8df39900b7f06e4f763d44` |
| `data/people/g1_body_normal.jpg` | src/conv.py | `2ca2f139a7b0164c73fa374b9b02273cbf3cb9c569d3cd897a29936baf1f5dbb` |
| `data/people/g1_head_color.jpg` | src/conv.py | `1f6dd7c251dd28aa736d48feb7fea63e93d99e427c31996197b54137c75bece9` |
| `data/people/g1_head_normal.jpg` | src/conv.py | `29e8c8081a359c84ab4dc663113089bbb291b25de6b75fd2363c0c5a35e09994` |
| `data/people/g2.fbx` | src/conv.py | `3359ca2820da8a85e06417f63dbaca21ddc5607b2194f857f07a1b640d2e45c3` |
| `data/people/g2_body_color.jpg` | src/conv.py | `03ec51960a66cb512b43d1a0392d9c4dabab0484090b5e3d5976361152523078` |
| `data/people/g2_body_normal.jpg` | src/conv.py | `cb6c03ccaae3727f6a0353b318da80840fe793bf2ed2c351bb98971a2cece79d` |
| `data/people/g2_head_color.jpg` | src/conv.py | `0797ff870d07a93db9ebd7c996bed658aaffb877cf06b4d2580969a76edb96c0` |
| `data/people/g2_head_normal.jpg` | src/conv.py | `a145b63aebdee0b547cdb2ed295aa9809bc0152f4f2fe6101e7ace509f86458a` |
| `data/people/m_crouch.fbx` | src/conv.py | `d3704294853eda39d566cb31b0e6a6c50bd3cc3c1bda9102c1156c1537c12eeb` |
| `data/people/m_idle.fbx` | src/conv.py | `818cc185af21390575f7fbfdeb3012ba2ce5969fbcb220ea725a2617b339a6e2` |
| `data/people/m_stroll.fbx` | src/conv.py | `57356aae720f92b04996fbacc28d17039a0d7ecc7846e6560ddf6a35c271afa0` |
| `data/people/m_talk.fbx` | src/conv.py | `ce7638f6a36e6f49d81f7eeedae3b820eafa35025f6429cc92803155c76926d8` |
| `data/people/m_walk.fbx` | src/conv.py | `e6805ae6b6b49fe10f06c1b17b14ddde90d09b9fea689ac34793df252f44dcd0` |
| `data/people/m_wave.fbx` | src/conv.py | `42ec91d2f077fe02321b2e929d878b10ec86936c3c43d11310001050a4d79c73` |
| `data/people/off.fbx` | src/conv.py | `6cb685dd59cef0bfb5b64cd72ff89d3b9ca5c199ac3a156f3088084af48ac3bd` |
| `data/people/off_body_color.jpg` | src/conv.py | `036858ff970feae76ff58d16e1d79f4f3f1c4cd8e7e726ece5e0e9602fa6e6b9` |
| `data/people/off_body_normal.jpg` | src/conv.py | `8f56a9204343a8b0615e4eaf5158312ca1f697dab1a7fea63004e7a04cff9f5d` |
| `data/people/off_head_color.jpg` | src/conv.py | `4369fdf30aa0d20bcf1bf500a1a84918656524dd07497c82e634f837a5927f26` |
| `data/people/off_head_normal.jpg` | src/conv.py | `04c8cfbbb4a88e751af32000aca0b87d49d989fba8d11d4b611d4d51903cfcf0` |
| `data/sim/m0.bin` | src/sim/tourney.c | `176bd1eb4618d709074dc75ba32389037d852fdf8b57db12ce25a551c9b00d40` |
| `data/sim/m1.bin` | src/sim/tourney.c | `5600152218f680df751386ce7797d0b062884171e16a992af2ac04cd69b61108` |
| `data/sim/m2.bin` | src/sim/tourney.c | `bc86f740642ef1fdb69605352a224e7493eb185c47099e794ed6a99517fe0eb2` |
| `data/sim/m3.bin` | src/sim/tourney.c | `5fbe464ce6207509fd6938aaddfb4dc4a3cc078beec598b391e36ee5ee5dec61` |
| `data/sim/r0.csv` | src/sim/tourney.c | `76ba1bcf452845fb4848517ce64932bc0f822c7627e91db74cf1ffe477faafe2` |
| `data/sim/r1.csv` | src/sim/tourney.c | `99f3fd87243b4eab4d7276dac0393e573bb500b78d18775bf43330ae10f683a5` |
| `data/sim/r2.csv` | src/sim/tourney.c | `a527706f64351edc39b01b45bcc97ab86b700ddbb2f50625cfa3c952a35ce47f` |
| `data/sim/r3.csv` | src/sim/tourney.c | `dc6380595e462f6b0cecddd0579d5227334f434dbe88bac59023a79cd36315b8` |
| `data/sim/t.npz` | src/sim/an.py | `65a9faf5fbc80c44a42feb984a4d2db07d4ec410893216ac7f362afeddb121d4` |
| `data/timeline.json` | src/tts.py | `4c589321fd632c9e8e2febf29b7a892c5245b09cc57f9f1856b603544af0fe06` |
| `data/vo.flac` | src/tts.py | `029c989fa024e1c8716d8df122b63bc0b4ed17950f1ba0794b45f2b4c465e424` |
