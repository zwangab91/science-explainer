# Inputs

Everything else in the film (magnets, strands, balance, collider, detector, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| inter-latin-400-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-400-normal.woff2, unpacked to TrueType with fontTools | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes |
| inter-latin-500-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-500-normal.woff2, unpacked to TrueType with fontTools | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes |
| inter-latin-600-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, files/inter-latin-600-normal.woff2, unpacked to TrueType with fontTools | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes |
| inter-greek-400-normal.ttf | Greek letters | same package, files/inter-greek-400-normal.woff2, unpacked the same way | `fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535` | SIL OFL 1.1 | yes |
| cormorant-garamond-latin-500-normal.ttf | title and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, files/cormorant-garamond-latin-500-normal.woff2, unpacked the same way | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes |
| cormorant-garamond-latin-600-normal.ttf | title and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, files/cormorant-garamond-latin-600-normal.woff2, unpacked the same way | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1 | yes |
| dots.json, bes3_kketa.json | bar chart: positions of the data points in Fig. 1(c), and the counts worked out from them | measured with `src/extract.py` from the PDF of arXiv 2312.05324v2 | `abb8f75ff49ce20d9dd572ac88425647bcb3b492b1abe8e1aa363fc27256a6d9`, `b3f395f02a1b4f53f0932879ade8de4135e61941142c76e61716873f2719209b` | numbers read from a published figure; the PDF is not included | yes |
| field.bin | gluon field, made by `src/lattice.cpp` | this folder | `765e2b155ec09dbf8570a8cebbef8d5cd1651e09a36cb43d1020498c51d91227` | made for this film | yes |
| events.json | particle breakups, made by `src/decays.py` | this folder | `39039ef17bb0c2adf11edd6f0eb2580506ae7fd186a9c1a0bc7973dd427b407c` | made for this film | yes |
| kokoro-v1.0.onnx, voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5`, `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches them |
| narration.flac, final-mix.flac, published.m4a | voice, finished sound, and the sound track as published | this folder | `8ed68ca24475fa2e80fa6803c2e8af4fef550d73279db669885d86acdf712515`, `81ff803ca1737592245bbdc3b4b44e26780086dc3c694435a2db3bbdaf431917`, `d4df8081284b036bc01831eac35568ec27baae97c63402bcca52c2d047bfff2d` | made for this film | yes |
