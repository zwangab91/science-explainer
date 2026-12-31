# Inputs

No photographs, footage, stock sounds or 3D models from elsewhere were used. The fonts and the voice model are the only outside material.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| InterDisplay-Medium.otf | all lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| JetBrainsMono-Medium.ttf | the two numbers 0.326 | Ubuntu 24.04 package fonts-jetbrains-mono 2.304+ds-4 (project: https://github.com/JetBrains/JetBrainsMono) | `712b76d2f7cabaa50799d5775b8de657b8ca07dd3abb95bd793effb71b754c8d` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| data/crc.txt | start of the critical zoom | this folder | `6c9bf347c70a6888c77910a079fd7abc5d703eff13080ac42253e0ed71cd34b6` | made for this film | yes |
| data/crit_b.npy.xz | critical-point picture, 14.7 million atoms, made by `sims.py crit 90` and `crit2.py` | this folder | `c4c7ca294c2695ca9eafc6ba06e06f59ed3d7b5595e42c5e5021cbb17558d890` | made for this film | yes |
| data/d3.npy.xz | 3D crowd, made by `sims.py d3` | this folder | `05dee771bb7330040d09aea0852125796306abfb6a7f165525e67c4c0104aad1` | made for this film | yes |
| data/flips.npz | times and places of coin clicks | this folder | `cb1d0fcba52cff20b6ef22d0416a48453aff94442a5376d9f093538ce27e9d91` | made for this film | yes |
| data/mesh.npz | surface of the 3D crowd, made by `s_three.py` | this folder | `e4c657e3dd4301ba364d0f1fd256165d1cf95112ab1277a630248b9151dd6a9b` | made for this film | yes |
| plates/empty.exr | Blender picture, made by `nailrun.py plates` | this folder | `39497ec0367060378aba86a91cf3aec97b39d50143f806dd44d6e944a0aaaf11` | made for this film | yes |
| plates/final084.exr | Blender picture, made by `nailend.py` | this folder | `0cbfb5c802c09b5a8ebbeae61e74fea42cacc64e8d78f9eabe35b1654b48568b` | made for this film | yes |
| plates/hang_base.exr | Blender picture, made by `nailrun.py plates` | this folder | `5c6433fa959c0e64e0594d5f276059e84464833ca893690363da041969ca456e` | made for this film | yes |
| plates/hang_g1.exr | Blender picture, made by `nailrun.py plates` | this folder | `92a6b5295b5ec074b9921e44fc6c18507cd01a608ac017630e4c3c2365f21bdc` | made for this film | yes |
| plates/hang_g2.exr | Blender picture, made by `nailrun.py plates` | this folder | `5e058b568a3bd3824aef1bb4d7f43debecd4290ffcbf61373bf3348024276cfa` | made for this film | yes |
| plates/lie_base.exr | Blender picture, made by `nailrun.py plates` | this folder | `d3fbd55d9776d83c7f2816785d66db11ace84f64dc439bda38e0d3984e68759e` | made for this film | yes |
| plates/lie_g1.exr | Blender picture, made by `nailrun.py plates` | this folder | `3128b704010ee21820b31702c126b31802a0a00e76b4cceb92906ad7519b3a61` | made for this film | yes |
| plates/lie_g2.exr | Blender picture, made by `nailrun.py plates` | this folder | `c504a01a30aab5094c7348bd654b9c3217b350138fe1d015a3b1862b1c4faba8` | made for this film | yes |
| audio/final-mix.flac | sound mix, made by `mix.py` | this folder | `cb7c4c1ecd62eef11a0f3f3697d4cb4da2d20cfea093452cfe6abd65c3ed9761` | made for this film | yes |
| audio/line-m5.flac | one narration line | this folder | `98716e3c310625cac053a8f5738e1148c3718a8f42fbc08f4ea226e104282a3d` | made for this film | yes |
| audio/narration.flac | voice track, made by `tts.py` | this folder | `47bd6e07f9d9c08cfa046e8daeb7938822ee1938168a3d0bcd7534395018f9df` | made for this film | yes |
| audio/subtitles.srt | captions, made by `fin.py` | this folder | `18412861cfc67edaed3d5e31992e8bfab6a4092b3031174d1130d18d42dbed45` | made for this film | yes |
| blender-frames-1.tar | optional: original Blender pictures of the fall and ending | next to this archive | `514927ddf1683ebf871f76d5071fd8e30fd29fcd62a1d4d9d77876b05e87bec2` | made for this film | separate file |
| blender-frames-2.tar | optional: original Blender pictures of the fall and ending | next to this archive | `2eb768586f3439de6ad5ab9be79178396298e8132dd3ff0bdd780830f3757968` | made for this film | separate file |
| blender-frames-3.tar | optional: original Blender pictures of the fall and ending | next to this archive | `4ef2e7f43fc689918b593ec080d1000f7a6aa54e7ecccea8293e52fa356f948e` | made for this film | separate file |

The Python packages, with exact versions, are in `requirements.txt` and come from https://pypi.org. Blender (bpy 5.3.1) is GPL 3.0.
