# Inputs

The film uses no photographs, footage, 3D models, music samples or data files. Everything seen and heard is calculated by the code in `src/`, except for the voice model and the two fonts.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Inter-Medium.otf | small labels | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | title and large labels | same package | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |

Made for this film by the code here, and included so that nothing has to be made again:

| File | What it is | Made by | SHA-256 |
|---|---|---|---|
| data/md.bin | simulated liquid water, 512 molecules | src/md.cpp | `15f9f306c2fd7e572413528bb096ed574e700f645ba522aee64d82b916d2f218` |
| data/times-first.json | sentence times as first recorded; pictures, music and labels follow these | src/tts.py | `576d1d10c7b00e44804c4d4dabaa019a7657b51464928ddca795f1e0822a8f90` |
| data/times-final.json | sentence times after the correction; captions follow these | src/patch.py | `fc16b2bd4c082bb7d90357e8072dbc901b3e6d3b5a1dcfecf45b42d119ff5cc0` |
| data/lw.txt | width of the view in the opening zoom, per frame | `render lw` | `8ed1cf4fcc2ab4a8a45a96686b3829085a360fb4a2b6e32a7ed7b6adb21c8544` |
| data/trk1.txt | position of the pebble-sized "you" on the wave | `render trk` | `439f40cca57b1f00f8ed7a1a9cabc36076d58019ab5a96bd6af6fd6c296929bb` |
| data/trk2.txt | position of the marble | `render trk` | `ded3219c950cb0d306adacee67e2868a656a7761de7f6d3984b9a60490fb8921` |
| data/o2.ass | all on-screen words with their times | src/ass.py, src/finish.py | `19aa95a98004a982a6a8c9981594f3eb29d4a60e92646d4513148320a8292535` |
| audio/narration-first.flac | narration as first recorded | src/tts.py | `7a83c06f8daf50cbb24c4233b8a58db2a25871db5c4737fd97499a34701a18ca` |
| audio/narration.flac | final narration, three lines corrected | src/patch.py | `50d6bd390c755cc1fc5b075e74096c6d2b24550f2ca05171cc38a590c8c13873` |
| audio/final-mix.flac | finished sound of the film | src/audio.py, ffmpeg loudnorm, src/finish.py | `24ca7ebbdb88e08fdf81d9a50a8175af69f78163e57f4d7ab27960084af0ff6d` |
| audio/subtitles.srt | captions | src/ass.py, src/finish.py | `47b7ce76e9fa1ee5c676c590a4056c371ed0456706545c64d4305c91b6b2a0b4` |
