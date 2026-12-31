# Inputs

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| kokoro-v1.0.onnx | narration (vo.py) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 | no, setup.sh |
| voices-v1.0.bin | narration (voice af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 | no, setup.sh |
| sherpa-onnx-whisper-base.en.tar.bz2 | optional proofreading (asr.py) | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542 | MIT (Whisper) | no, WITH_ASR=1 setup.sh |
| fonts/cormorant-garamond-*.ttf | titles | npm package @fontsource/cormorant-garamond (converted from woff to ttf) | see below | SIL OFL 1.1 | yes |
| fonts/inter-*.ttf | labels | npm package @fontsource/inter (converted; inter-ext is the latin-ext subset) | see below | SIL OFL 1.1 | yes |
| fonts/dejavu.ttf | spare symbol font | DejaVu Sans, https://dejavu-fonts.github.io | see below | DejaVu / Bitstream Vera licence | yes |

No pictures, textures, 3D models, video models or outside data are used. Everything on screen is computed by the code in src/.

```
cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64  cormorant-garamond-latin-500-italic.ttf
7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e  cormorant-garamond-latin-500-normal.ttf
1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa  cormorant-garamond-latin-600-normal.ttf
7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954  dejavu.ttf
73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c  inter-ext.ttf
fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535  inter-greek-400-normal.ttf
253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3  inter-latin-400-normal.ttf
4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862  inter-latin-500-normal.ttf
8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26  inter-latin-600-normal.ttf
```
