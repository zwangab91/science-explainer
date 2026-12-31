# Inputs

Everything else in the film (particles, fog, glass, stars, galaxy, music, sound effects) is made by the code in `src/`. No photographs or stock footage are used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| cormorant-garamond-latin-500-italic.ttf | title and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz (SHA-256 `dea27f7f4bdd9e68244d7f3cfb3275eb1ad956310bf336b717858c3aaaf20984`), folder files, .woff2 converted to .ttf with fontTools | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-500-normal.ttf | title and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz (SHA-256 `dea27f7f4bdd9e68244d7f3cfb3275eb1ad956310bf336b717858c3aaaf20984`), folder files, .woff2 converted to .ttf with fontTools | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-600-normal.ttf | title and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz (SHA-256 `dea27f7f4bdd9e68244d7f3cfb3275eb1ad956310bf336b717858c3aaaf20984`), folder files, .woff2 converted to .ttf with fontTools | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-400-normal.ttf | labels, clock and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz (SHA-256 `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0`), folder files, .woff2 converted to .ttf with fontTools | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-500-normal.ttf | labels, clock and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz (SHA-256 `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0`), folder files, .woff2 converted to .ttf with fontTools | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-600-normal.ttf | labels, clock and numbers | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz (SHA-256 `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0`), folder files, .woff2 converted to .ttf with fontTools | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes, `src/fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart, speed 0.95) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| pynucastro 3.2.0 | nuclear reaction rates (JINA REACLIB) for `phys/bbn.py` | https://pypi.org/project/pynucastro/3.2.0/ | pinned by version | BSD 3-Clause | no, `setup.sh` fetches it |
| bpy 5.3.1 (Blender) | the three glass pictures | https://pypi.org/project/bpy/5.3.1/ | pinned by version | GPL 3.0 | no, `setup.sh` fetches it with BLENDER=1 |
| wide.jpg | glass of water, made by `src/glass/glass.py` | this folder | `c8a4f4819bb5fc5e6bbdd396772baf05ddb48187c26f54c5e76b0b7918c1dc62` | made for this film | yes, `src/glass/` |
| low.jpg | glass of water, made by `src/glass/glass.py` | this folder | `4fe7a7c990c0c815487810a25375f8ac3c42cefb9edc72b4a47c1a078b06dc1c` | made for this film | yes, `src/glass/` |
| x4.jpg | glass of water, made by `src/glass/glass.py` | this folder | `505baaad66df847f9470a1be9ee51d87cc636d84911cf60ca090caf94687627c` | made for this film | yes, `src/glass/` |
| A.npz, B.npz | particle motion, made by `src/sim.py` | this folder | see `inputs.sha256` | made for this film | yes, `src/cache/` |
| bbn.json, therm.npz | nuclear calculation, made by `src/phys/bbn.py` | this folder | see `inputs.sha256` | made for this film | yes, `src/phys/` |
| narration.flac | recorded voice, made by `src/vo.py` (lossless) | this folder | `661a752809b29ed5ebe85fb24cb5525d11b3250efcd380b6d4bb24ce80066950` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound before AAC, 24-bit, for listening or reuse | this folder | `893c40577b627c652ad303380a32e06a0f0457ac1ad5ae5e0c5de645aeac89af` | made for this film | yes, `audio/` |
| final-mix.m4a | the published film's own compressed sound, joined by `build.sh` | this folder | `8fe7751ea1f8c5cbac347efdfaa3aeb7a28bdb37ca8ac3a1484797006b66f232` | made for this film | yes, `audio/` |

The `F` table in `eng.py` also names a Greek, an extended Inter and a DejaVu font. This film never opens them, so they are not included.
