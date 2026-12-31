# Input files

| File | Used in | Where it comes from | SHA-256 | Licence | Included |
| --- | --- | --- | --- | --- | --- |
| kokoro-v1.0.onnx | vo.py | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 | no, setup.sh fetches it |
| voices-v1.0.bin | vo.py | same release | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 | no, setup.sh fetches it |
| sherpa-onnx-whisper-base.en | asr.py (proofreading only, not needed for the film) | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 |  | MIT | no; unpack into models/ |
| deterministic_2_8_deg.pkl (NeuralGCM) | src/wx/run.py | https://storage.googleapis.com/neuralgcm/models/v1/deterministic_2_8_deg.pkl | bdec1b4612c7385fc492aa031db252c66fb74b788a7efbb118b8b60b06644d3e | CC BY-SA 4.0 | no, setup.sh fetches it |
| ic2_8_2026-01-01T00.nc (ERA5, 1 January 2026, 00 UTC, regridded) | src/wx/run.py | made by ic.py from gs://gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3 | 7f24c3f9db5e49e140188adb05a24bf9495a24c48ca67ab74d25c4baf33401c5 | Copernicus licence: contains modified Copernicus Climate Change Service information 2026 | yes |
| Two sets of weather analyses | src/wx/anl.py (a check, not on screen) | gs://weatherbench2/datasets/ (hres_t0, era5) |  | CC BY 4.0 / Copernicus | no; read over the network |
| a.npy | the twin Earth scenes | made by src/wx/run.py | ce31f2c32ec21e0af7f6705d2c536d2bec00a4954ce3fd6d16736e6888abac0e | own calculation | yes |
| b.npy | the twin Earth scenes | made by src/wx/run.py | d87004057d70a4911538bf7e7bc564041839a7c318a07aecb0e3a7cf06fe7c91 | own calculation | yes |
| pert.npy | the twin Earth scenes | made by src/wx/run.py | 8721dbcc4bcd7b230351a4ab8666e0b88ee112aaea6d70c4d8ccdb778b038227 | own calculation | yes |
| earth-blue-marble.jpg | Earth | npm package three-globe, folder example/img (NASA Blue Marble) | 228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01 | MIT package, NASA public domain | yes |
| earth-water.png | Earth | npm package three-globe, folder example/img (NASA Blue Marble) | 3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3 | MIT package, NASA public domain | yes |
| cormorant-garamond-latin-400-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | 7ee0a9b067f813dc86a91a959a3684046cc94f629114e82afa8730e16db473ca | SIL Open Font Licence | yes |
| cormorant-garamond-latin-400-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | 25783352675a412612e5e9eecb232ef8c64aadb7dbe24d6c997a693331be8351 | SIL Open Font Licence | yes |
| cormorant-garamond-latin-500-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64 | SIL Open Font Licence | yes |
| cormorant-garamond-latin-500-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | 7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e | SIL Open Font Licence | yes |
| cormorant-garamond-latin-600-italic.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | 5c750663bb0fa4539dd1908eb1242518a5d14bb9dd277e3c45740f2d4778a430 | SIL Open Font Licence | yes |
| cormorant-garamond-latin-600-normal.ttf | on-screen text | npm @fontsource/cormorant-garamond, converted to ttf | 1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa | SIL Open Font Licence | yes |
| dejavu-mono.ttf | on-screen text | https://dejavu-fonts.github.io | c805f9436dbc268644c1d9584f01a601a653e028e08fd74b9b949f6cf8304d88 | Bitstream Vera licence | yes |
| dejavu.ttf | on-screen text | https://dejavu-fonts.github.io | 7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954 | Bitstream Vera licence | yes |
| inter-ext.ttf | on-screen text | npm @fontsource/inter, converted to ttf | 73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c | SIL Open Font Licence | yes |
| inter-greek-400-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535 | SIL Open Font Licence | yes |
| inter-greek-500-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | 6be5d3f8a274b7d2707df23f5342baa17b5cc7e1cfd1bb71a8f8ad5c90d87cd1 | SIL Open Font Licence | yes |
| inter-greek-600-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | f10f166d5f9cf7e4a527502de0dac7d38416cea1f47065dac176be43f164e34a | SIL Open Font Licence | yes |
| inter-latin-400-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | 253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3 | SIL Open Font Licence | yes |
| inter-latin-500-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | 4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862 | SIL Open Font Licence | yes |
| inter-latin-600-normal.ttf | on-screen text | npm @fontsource/inter, converted to ttf | 8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26 | SIL Open Font Licence | yes |
| vo.flac | narration | made by vo.py | 8d655ea8db5d424ebe19b64c90834643278cbc623982003b24f353a29452840e | own work | yes |
| mix.flac | final sound | made by audio.py (music and effects are synthesised, no samples) | a4720bacde8d14087b00866d66a51e644f685fe92f40718317c88f7cc7df1c50 | own work | yes |
