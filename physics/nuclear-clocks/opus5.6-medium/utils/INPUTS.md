# Inputs
No stock footage, pictures or video-generation model was used. Every picture is computed by the code here. There are no texture or image files.

| File (inside src/) | What | From | Licence |
|---|---|---|---|
| fonts/cormorant-garamond-* | titles | https://www.npmjs.com/package/@fontsource/cormorant-garamond | SIL Open Font License 1.1 |
| fonts/inter-* | labels | https://www.npmjs.com/package/@fontsource/inter | SIL Open Font License 1.1 |
| fonts/dejavu.ttf | one fallback sign, not used in this film | https://dejavu-fonts.github.io | Bitstream Vera / DejaVu licence |
| land.npz | dots of the world map, made by land.py from land-110m.json (SHA-256 ead5f68119c49a9250902e7da303bcb209341bbb8fefe7369a439b48b704658a) | https://registry.npmjs.org/world-atlas/-/world-atlas-2.0.2.tgz, itself made from Natural Earth | data public domain; package ISC, licence in world-atlas-LICENSE |
| kokoro-v1.0.onnx, voices-v1.0.bin (354 MB, not in the archive; `WITH_VOICE=1 ./setup.sh` fetches them into models/ and checks them) | narration voice af_heart | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | Apache 2.0 |
| sherpa-onnx-whisper-base.en (optional, only for checking the narration) | speech to text | https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models | MIT |

The recorded narration (`src/audio/vo.flac`) and final sound mix (`src/audio/mix.flac`) and the published film's compressed sound (`src/audio/final-mix.m4a`) are included, so the voice model is needed only to record it again.

Everything except the voice and speech-to-text models is included.

## SHA-256

    f65b6ec6e571f88e353a42a32490069727593f946c6d95bf6b9320799d36b8f9  src/audio/final-mix.m4a
    fb41e8c37c82e6319c14af6e33964d2cef4e107cc2ce9604c228f7a587a03e8e  src/audio/mix.flac
    7da7ad83ebd529391a340be4aa57eb0cad1af14c58f92111cf00d6ad86d6ebbc  src/audio/vo.flac
    7ee0a9b067f813dc86a91a959a3684046cc94f629114e82afa8730e16db473ca  src/fonts/cormorant-garamond-latin-400-italic.ttf
    25783352675a412612e5e9eecb232ef8c64aadb7dbe24d6c997a693331be8351  src/fonts/cormorant-garamond-latin-400-normal.ttf
    cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64  src/fonts/cormorant-garamond-latin-500-italic.ttf
    7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e  src/fonts/cormorant-garamond-latin-500-normal.ttf
    5c750663bb0fa4539dd1908eb1242518a5d14bb9dd277e3c45740f2d4778a430  src/fonts/cormorant-garamond-latin-600-italic.ttf
    1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa  src/fonts/cormorant-garamond-latin-600-normal.ttf
    7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954  src/fonts/dejavu.ttf
    73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c  src/fonts/inter-ext.ttf
    fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535  src/fonts/inter-greek-400-normal.ttf
    6be5d3f8a274b7d2707df23f5342baa17b5cc7e1cfd1bb71a8f8ad5c90d87cd1  src/fonts/inter-greek-500-normal.ttf
    f10f166d5f9cf7e4a527502de0dac7d38416cea1f47065dac176be43f164e34a  src/fonts/inter-greek-600-normal.ttf
    253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3  src/fonts/inter-latin-400-normal.ttf
    4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862  src/fonts/inter-latin-500-normal.ttf
    8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26  src/fonts/inter-latin-600-normal.ttf
    aae530400a5704f0f3022a74f561fe1438171c72db47b67011663e0a75e9ec49  src/land.npz
    7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5  kokoro-v1.0.onnx
    bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d  voices-v1.0.bin
