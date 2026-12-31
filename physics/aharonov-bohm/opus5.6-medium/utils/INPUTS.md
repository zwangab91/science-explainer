# Inputs

There are no photographs, textures, 3D models or stock sounds. Everything on screen and all music and effects are calculated by the code in `src/`.
The only outside inputs are fonts and the voice model.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| inter-latin-400-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-400-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-500-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-500-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-600-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-600-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-normal.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-500-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-600-normal.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-600-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-italic.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-500-italic.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/vo.py` | this folder | `4c667f3861b64d70e18e6a1012cdefa1a1258da16646951b5f22d47168041dcb` | made for this film | yes, `audio/` |
| final-mix.flac | sound mix before the loudness step, made by `src/audio.py` | this folder | `3407f2f331dec5926271cf44e06c584080df2c137c454dac41f37b997e640834` | made for this film | yes, `audio/` |
| st_0.000.npy.xz | calculated electron wave with the magnet off, made by `src/sim.py` | this folder | `34756a61aa3625156efdd029fafdde6aa1f8f350f8752497722b9fe150205eb3` | made for this film | yes, `data/` |
