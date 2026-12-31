# Inputs

Everything else in the film (diagrams, paper, wood, basketball court, van, street, electrons, proton, music, sound effects) is made by the code in `src/`.
No photographs, footage, sound samples or downloaded 3D models are used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| inter-latin-400-normal.ttf | labels | npm package @fontsource/inter 6.0.2, https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-400-normal.woff2`, unpacked to TTF | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-500-normal.ttf | labels | npm package @fontsource/inter 6.0.2, https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-500-normal.woff2`, unpacked to TTF | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-600-normal.ttf | labels | npm package @fontsource/inter 6.0.2, https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-600-normal.woff2`, unpacked to TTF | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-600-normal.ttf | film title | npm package @fontsource/cormorant-garamond 6.0.2, https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-600-normal.woff2`, unpacked to TTF | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-normal.ttf | listed in the code | npm package @fontsource/cormorant-garamond 6.0.2, https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-500-normal.woff2`, unpacked to TTF | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-italic.ttf | listed in the code | npm package @fontsource/cormorant-garamond 6.0.2, https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-500-italic.woff2`, unpacked to TTF | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1 | yes, `fonts/` |
| inter-greek-400-normal.ttf | the letter alpha | npm package @fontsource/inter 6.0.2, https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-greek-400-normal.woff2`, unpacked to TTF | `fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535` | SIL OFL 1.1 | yes, `fonts/` |
| inter-ext.ttf | listed in the code | npm package @fontsource/inter 6.0.2, https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-ext-400-normal.woff2`, unpacked to TTF, character table edited | `73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c` | SIL OFL 1.1 | yes, `fonts/` |
| myn-latin.ttf | listed in the code | npm package @fontsource/mynerve 6.0.2, https://registry.npmjs.org/@fontsource/mynerve/-/mynerve-6.0.2.tgz, `files/mynerve-latin-400-normal.woff2`, unpacked to TTF | `8db10a27810f161e2c5da0779d1231a9d17ad9f2db24bd8e346f93194b9961af` | SIL OFL 1.1 | yes, `fonts/` |
| myn-greek.ttf | listed in the code | npm package @fontsource/mynerve 6.0.2, https://registry.npmjs.org/@fontsource/mynerve/-/mynerve-6.0.2.tgz, `files/mynerve-greek-400-normal.woff2`, unpacked to TTF | `9ea765611d0e3af17a33dbe843c7b75e13d088165ae68bdadd8586c22962928b` | SIL OFL 1.1 | yes, `fonts/` |
| dejavu.ttf | listed in the code | npm package dejavu-fonts-ttf 2.37.3, https://registry.npmjs.org/dejavu-fonts-ttf/-/dejavu-fonts-ttf-2.37.3.tgz, `ttf/DejaVuSans.ttf` | `7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954` | DejaVu / Bitstream Vera licence (free) | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| diag5.pkl | list of all diagrams, made by `diagrams.py 5` | this folder | `1bee054eea29a72a8134aa872ea68e21ac3859c51fbc9e0fb4023da22efb5e99` | made for this film | yes, `data/` |
| van_wide_base.exr | the van, made by `src/bl/van.py` | this folder | `6ecfeb205e56e29dce5a7845fdb11c3086de6889bfc5997753f221c2c4dc90cb` | made for this film | yes, `plates/` |
| van_wide_red.exr | the van, made by `src/bl/van.py` | this folder | `b8cefa2fda3c02c171a24b680c95119904d7b4071b084541027954517539f487` | made for this film | yes, `plates/` |
| van_wide_green.exr | the van, made by `src/bl/van.py` | this folder | `b847717ee8fb93f04346dc318e387c269a5adb7a63017463b47fda3dc99dd3a8` | made for this film | yes, `plates/` |
| van_close_base.exr | the van, made by `src/bl/van.py` | this folder | `3871641dab11e59817e8fbe1fed5118ac1e0f7bc31c2a6e60e36fa661688729c` | made for this film | yes, `plates/` |
| van_close_red.exr | the van, made by `src/bl/van.py` | this folder | `b83cefded33bb6988ef17a9598c5724ffc35a27f538b82404ef30a0f25a8484a` | made for this film | yes, `plates/` |
| narration.flac | voice track, made by `vo.py` (for listening, the build does not read it) | this folder | `4d4a5718481604f5a6836b41dc1fa86a4e65129f4d1f0789dc769f15ef8135d1` | made for this film | yes, `audio/` |
| final-mix.flac | sound mix made by `audio.py`, 24 bit, before the last gain step (the build does not read it) | this folder | `d21d628b24d49260870616b344f2e21366f99c4aec3c2c7c6f00cf4bd58a42a7` | made for this film | yes, `audio/` |
| final-mix.m4a | the published film's own compressed sound | this folder | `d518df71812479612ee8edb02982c615ce6303ac878ad4ca23c9aa1eb6dad64e` | made for this film | yes, `audio/` |

"Listed in the code" means the font is in the program's table but no letter in this film uses it.

The licence texts are in `licenses/`. The numbers from published measurements and calculations are in `src/app/physics.py`; their sources are in the film's sources sheet.
