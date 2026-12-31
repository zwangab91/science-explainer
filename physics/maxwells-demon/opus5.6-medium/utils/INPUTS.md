# Inputs

No outside photographs, footage, music, 3D models or measured data are used. Everything seen is drawn by the code in `src/web`, and the music and effects are computed in `src/audio.py`.

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Kokoro voice model `kokoro-v1.0.onnx` | narration (`src/tts.py`) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no (size), setup.sh fetches it |
| Kokoro voices `voices-v1.0.bin` (voice `af_heart`) | narration | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no (size), setup.sh fetches it |
| Chrome for Testing headless shell 159.0.8154.112, Linux x64 | draws the frames | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | see the licence file in the download | no, setup.sh fetches it |
| three.js 0.188.0 | 3D drawing | npm `three@0.188.0` | integrity hash in `src/web/package-lock.json` | MIT | no, setup.sh fetches it |
| playwright-core 1.66.1 | drives the browser | npm `playwright-core@1.66.1` | in `package-lock.json` | Apache 2.0 | no, setup.sh fetches it |
| three-globe 2.45.7 | installed but not used by this film | npm `three-globe@2.45.7` | in `package-lock.json` | MIT | no |
| Fraunces 500 (`fraunces-latin-500-normal.woff2`) | loaded for on-screen text | npm `@fontsource/fraunces@6.0.3` | `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 | no, setup.sh fetches it |
| Inter 500 and 600 | labels | npm `@fontsource/inter@6.0.2` | `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865`, `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 | no, setup.sh fetches it |
| Cormorant Garamond 500 and 600 | title and serif text | npm `@fontsource/cormorant-garamond@6.0.2` | `dc618acccd057dd191a8ee5fd66f207faefdeda34cff140769f1625e3231d867`, `b31e87524dd4624990762f7d701c5b27d03259ba146043df20cf97c902bfaae4` | SIL OFL 1.1 | no, setup.sh fetches it |
| Python packages | simulations, voice, sound | PyPI, versions in `requirements.txt` | not pinned by hash | each package's own | no, setup.sh fetches them |

## Made by this film's code and included in `data/`

| File | Made by | SHA-256 |
|---|---|---|
| `data/head.bin` | `src/sim/demon.py` | `260c39913a949e5f854b19ee1a046803c1b8638d3d9a9517f659ed13104fc090` |
| `data/horn.bin` | `src/sim/demon.py` | `74988fc8b809c452d1de69eaeb87de6300e214e01d32744bfd6af0d2c3dc7a82` |
| `data/mix.flac` | `src/audio.py` | `46c9f4e0b840781bf4e5856a10a0d13285258ee60ec678b12e894992124be8d1` |
| `data/timeline.json` | `src/tts.py` | `c0146659c864b4d7a8cb172d6c651d83e93c1eb771d19236619f41e81bdae938` |
| `data/torso.bin` | `src/sim/demon.py` | `9280cbe566de1e993b36cfc4181377fb10c31c30d49f424679e2d806473b42db` |
| `data/vo.flac` | `src/tts.py` | `a59c2f59cc37da714c8b957b28e7c09846491617bb598d604f6871c528f15149` |
| `data/sim/flap.bin` | `src/sim/gas.cpp (command in build.sh)` | `ac0f1edcefd15ab94cc1c49e71d55b4bbf8544c8431fc6ead1436b0e8fddc230` |
| `data/sim/hook.bin` | `src/sim/gas.cpp (command in build.sh)` | `3bf9bd3d68fd429a2f0409a33872fb2a9b1de2c37041a550ba0d8bfa206cd58a` |
| `data/sim/open.bin` | `src/sim/gas.cpp (command in build.sh)` | `550ec9e7c63af6adea5cbd570cc27e9efb809645d8885af4fad3b53165050549` |
| `data/sim/open2.bin` | `src/sim/gas.cpp (command in build.sh)` | `5d0d6402b5714ded6bd6bc323d15d10ba7efd5667dcf9a0df7b0a0b39b400b4e` |
| `data/sim/sort.bin` | `src/sim/gas.cpp (command in build.sh)` | `a187b0f3717c5935a50e807ca80d516a6afe24ea5e706a372bf2c8207ea87330` |
