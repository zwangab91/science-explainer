# Input files

Everything the code did not make itself. All of these are included, so nothing needs to be fetched for a normal build.

| File | Where used | Where it comes from | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| `src/cache/pantheon_plus.dat` | supernova graph (0:47) | https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat | `1cb0fc379ef066afdc2ffd1857681cc478024570d8a3eba284fb645775198cf8` | public data release; cite Scolnic et al. 2022 and Brout et al. 2022 | yes |
| `src/cache/earth-blue-marble.jpg` | turning Earth | npm three-globe 2.45.7, `example/img/earth-blue-marble.jpg` (https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz) | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | package MIT; NASA image, public domain | yes |
| `src/cache/earth-night.jpg` | turning Earth | same package, `example/img/earth-night.jpg` | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | package MIT; NASA image, public domain | yes |
| `src/cache/clouds.png` | turning Earth | same package, `example/clouds/clouds.png` | `35c46d8b29651a99e482401f33ed752bf4625837435fb3a89bb0032f72b88a3a` | package MIT | yes |
| `src/fonts/cormorant-garamond-latin-400-italic.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-400-italic.woff2`, converted to ttf | `7ee0a9b067f813dc86a91a959a3684046cc94f629114e82afa8730e16db473ca` | SIL Open Font License 1.1 | yes |
| `src/fonts/cormorant-garamond-latin-400-normal.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-400-normal.woff2`, converted to ttf | `25783352675a412612e5e9eecb232ef8c64aadb7dbe24d6c997a693331be8351` | SIL Open Font License 1.1 | yes |
| `src/fonts/cormorant-garamond-latin-500-italic.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-500-italic.woff2`, converted to ttf | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL Open Font License 1.1 | yes |
| `src/fonts/cormorant-garamond-latin-500-normal.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-500-normal.woff2`, converted to ttf | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL Open Font License 1.1 | yes |
| `src/fonts/cormorant-garamond-latin-600-italic.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-600-italic.woff2`, converted to ttf | `5c750663bb0fa4539dd1908eb1242518a5d14bb9dd277e3c45740f2d4778a430` | SIL Open Font License 1.1 | yes |
| `src/fonts/cormorant-garamond-latin-600-normal.ttf` | lettering | npm @fontsource/cormorant-garamond, `files/cormorant-garamond-latin-600-normal.woff2`, converted to ttf | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL Open Font License 1.1 | yes |
| `src/fonts/dejavu.ttf` | lettering | DejaVuSans.ttf, https://dejavu-fonts.github.io | `7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954` | DejaVu licence (free) | yes |
| `src/fonts/inter-ext.ttf` | lettering | npm @fontsource/inter, latin-ext subset, converted from woff2 | `73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-greek-400-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-greek-400-normal.woff2`, converted to ttf | `fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-greek-500-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-greek-500-normal.woff2`, converted to ttf | `6be5d3f8a274b7d2707df23f5342baa17b5cc7e1cfd1bb71a8f8ad5c90d87cd1` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-greek-600-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-greek-600-normal.woff2`, converted to ttf | `f10f166d5f9cf7e4a527502de0dac7d38416cea1f47065dac176be43f164e34a` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-latin-400-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-latin-400-normal.woff2`, converted to ttf | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-latin-500-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-latin-500-normal.woff2`, converted to ttf | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL Open Font License 1.1 | yes |
| `src/fonts/inter-latin-600-normal.ttf` | lettering | npm @fontsource/inter, `files/inter-latin-600-normal.woff2`, converted to ttf | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL Open Font License 1.1 | yes |
| `models/kokoro-v1.0.onnx`, `models/voices-v1.0.bin` | voice (only for REMAKE=1) | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 , fetched by setup.sh | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5`, `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no |
| `models/sherpa-onnx-whisper-base.en/` | `checks/asr.py` only | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | not needed for the film | MIT | no |

The fonts are ready-made ttf conversions. Converting the woff2 files again gives the same letter shapes but perhaps not the same bytes, so use the included files.

## Made by the code, included to save time

`build.sh` uses these when they are there. `REMAKE=1` makes them again.

| Files | Made by |
|---|---|
| `src/audio/vo.flac`, `src/cues.json` (recorded narration and sentence times) | `vo.py` |
| `src/audio/mix.flac` (final sound mix, 24 bit) | `audio.py` |
| `src/cache/world.npz`, `src/cache/map.npy` (galaxy positions) | `sim/nb.py`, `world.py`, `mapcache.py` |
| `src/gal/h_*.npy`, `src/gal/atlas.npy` (4 large and 36 small galaxy pictures) | `hero.py`, `atlas.py`, `atlas_pack.py` |
| `src/loaf/` pictures (raisin loaf) | `loaf/bg.py`, `loaf/loaf.py` (Blender) |

No picture, clip, voice or music comes from an image or video generation model. The voice is the open Kokoro text-to-speech model, voice `af_heart`.
