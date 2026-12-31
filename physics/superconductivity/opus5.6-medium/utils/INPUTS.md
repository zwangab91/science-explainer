# Inputs

Everything the film uses that was not written for it. No photographs, video, music or data files from elsewhere are used. Published measurements that appear in the film are typed into `src/film.py` and `src/phys.py`; their sources are in `sources-and-accuracy.md`.

| file | where used | address | SHA-256 | licence | included |
|---|---|---|---|---|---|
| kokoro-v1.0.onnx | the voice (`vo.py`) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache-2.0 | no, setup.sh fetches it |
| voices-v1.0.bin | the voice, "af_heart" | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache-2.0 | no, setup.sh fetches it |
| sherpa-onnx-whisper-base.en | optional check of the voice (`asr.py`), not used in the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | the three files used are listed in setup.sh | MIT | no, ASR=1 ./setup.sh fetches it |
| fonts/cormorant-garamond-latin-400-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | 7ee0a9b067f813dc86a91a959a3684046cc94f629114e82afa8730e16db473ca | OFL-1.1 | yes |
| fonts/cormorant-garamond-latin-400-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | 25783352675a412612e5e9eecb232ef8c64aadb7dbe24d6c997a693331be8351 | OFL-1.1 | yes |
| fonts/cormorant-garamond-latin-500-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64 | OFL-1.1 | yes |
| fonts/cormorant-garamond-latin-500-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | 7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e | OFL-1.1 | yes |
| fonts/cormorant-garamond-latin-600-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | 5c750663bb0fa4539dd1908eb1242518a5d14bb9dd277e3c45740f2d4778a430 | OFL-1.1 | yes |
| fonts/cormorant-garamond-latin-600-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted from woff to ttf | 1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa | OFL-1.1 | yes |
| fonts/dejavu.ttf | on-screen text | https://dejavu-fonts.github.io (DejaVu Sans) | 7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954 | DejaVu / Bitstream Vera licence (free to share) | yes |
| fonts/inter-ext.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | 73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c | OFL-1.1 | yes |
| fonts/inter-greek-400-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535 | OFL-1.1 | yes |
| fonts/inter-greek-500-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | 6be5d3f8a274b7d2707df23f5342baa17b5cc7e1cfd1bb71a8f8ad5c90d87cd1 | OFL-1.1 | yes |
| fonts/inter-greek-600-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | f10f166d5f9cf7e4a527502de0dac7d38416cea1f47065dac176be43f164e34a | OFL-1.1 | yes |
| fonts/inter-latin-400-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | 253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3 | OFL-1.1 | yes |
| fonts/inter-latin-500-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | 4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862 | OFL-1.1 | yes |
| fonts/inter-latin-600-normal.ttf | on-screen text | npm @fontsource/inter, converted from woff to ttf | 8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26 | OFL-1.1 | yes |

Made by this package, included so that they need not be computed again:

| file | made by | SHA-256 |
|---|---|---|
| src/cache/ball.npz | phys.py ball | 391bd6778f442042ed38b44af52779f6c2e7b7fd55d0fb2472d060b18ba1a7ce |
| src/cache/bowl.npz | phys.py bowl | ab2e238a4899c6979e0a95d6476e81887e28c36b5cbf442f125962786b975c55 |
| src/cues.json | vo.py | 888d9efa1197fbd079c7af18e5865d80f490237cdd0f9fa397eaf1dd623eb82d |
| src/audio/narration.flac | vo.py | 840a544f309fb640fb84be9631134053d90c30de10b374d8ac02d41fdbed1fbf |
| src/audio/mix.flac | audio.py | ded51c14c764abfa1abf912707d61ea194bbf493e2d1e2ed333786cfcf5a5752 |
