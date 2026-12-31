# Inputs

There are no photographs, textures, 3D models or stock sounds. Everything on screen and all music and effects are calculated by the code in `src/`.
The only outside inputs are fonts and the voice model.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| inter-latin-400-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-400-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-500-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-500-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-600-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-latin-600-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes, `fonts/` |
| inter-greek-400-normal.ttf | the ohm sign | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, file files/inter-greek-400-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-normal.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-500-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-600-normal.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-600-normal.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1 | yes, `fonts/` |
| cormorant-garamond-latin-500-italic.ttf | title, years, quotations | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, file files/cormorant-garamond-latin-500-italic.woff2, unpacked from WOFF2 to TTF (font tables compared: identical) | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/vo.py` | this folder | `ff0bcc0fb442e9467461fa9fcd1fd07343a7a072a883249c5ff28645039216ab` | made for this film | yes, `audio/` |
| final-mix.flac | sound mix before the loudness step, made by `src/audio.py` (for listening; the build does not need it) | this folder | `f46d88f7ab1ea26eb4474770ea22d2902ea8674a7ac4b74d9c64545f3f051116` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `d883464c5b486dcf42a2ec863e4a410f4e871599a5ddec1937ef2a3ed2b697dd` | made for this film | yes, `audio/` |
| wave_0.npz | electron wave in an ordinary strip, made by `src/wave.py 0 22` | this folder | `a79d06e5c579a441c522f10fda7d3e4eca8d6d8f8ade42ea643d404cc57b3d7c` | made for this film | yes, `data/` |
| wave_B.npz | electron wave in a strong magnetic field with flaws, made by `src/wave.py B 56` | this folder | `69a78ae46f3a29fd02983a5e24f99dae99e38cae377a0f1f4ef1632f7ad7e132` | made for this film | yes, `data/` |
| wave_C.npz | the same field without flaws, made by `src/wave2.py C 46` | this folder | `e25c35bb9b41e9812bf1ba10dd17e698c016c3656459ca0c0c9817c770728109` | made for this film | yes, `data/` |
| lanes.npz | edge lanes, made by `src/lanes.py` | this folder | `7e879fa2afc0e0bd950c95b440411da71124323cfbea0717a1ba787dbacb758b` | made for this film | yes, `data/` |
| V.npy | hills and hollows of the flawed chip, made by `src/land.py` | this folder | `56ad6389be356c5ecac21c340395420590dbf7820645b2c5866fcbf770f4c1ac` | made for this film | yes, `data/` |
| stair.npy | staircase, made by `src/stair.py` | this folder | `1c713c87f0ba01ee0ef82d347c844143a62723db149b660b5d29563029c589be` | made for this film | yes, `data/` |
| stair_nu.npy | filling values of the staircase, made by `src/stair.py` | this folder | `dba33e026934bc09ac91882f25179b85ce4367dd21009db650523a639c3feb8a` | made for this film | yes, `data/` |
| flow_0a.npy | drifting electrons, made by `src/flows.py` | this folder | `d525e99b2abb69995f49b58e2323a3b114294dba523b944dd727f158ea9c2b51` | made for this film | yes, `data/` |
| flow_0b.npy | drifting electrons, made by `src/flows.py` | this folder | `ebc3f260008e5dafb99087f0273d60783cd7283255e1ee543bfe0da71dc29139` | made for this film | yes, `data/` |
| flow_1a.npy | drifting electrons, made by `src/flows.py` | this folder | `afada44be889d15f627c0bd6a7897902bb3a931be3bdffc97cb3660cfff57e6b` | made for this film | yes, `data/` |
| flow_1b.npy | drifting electrons, made by `src/flows.py` | this folder | `4de611d50445b7ab33d16c06e3402f5fbafcf833dd4f3a729eb448c82a386f17` | made for this film | yes, `data/` |
