# Inputs

Everything else in the film (skin, cells, electron clouds, proton, ladder, black hole, music, sound effects) is made by the code in `src/`.
Licence texts are in `licenses/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| hand.glb | the hand | https://registry.npmjs.org/@webxr-input-profiles/assets/-/assets-1.0.20.tgz, file dist/profiles/generic-hand/right.glb | `291790c14f7f88a7f9bd35330c47392ed8e8d395ae6728f4bb7089f1bc1f2b96` | MIT | yes, `src/` |
| 20240101-pdb1kx5.gz | every DNA and protein atom (PDB entry 1KX5, Davey et al. 2002) | https://pdbsnapshots.s3.us-west-2.amazonaws.com/20240101/pub/pdb/data/structures/divided/pdb/kx/pdb1kx5.ent.gz | `b0de1ad47e50e4cbd60903aa6d654acef9a332a897611771d3fc26de191bb2cf` | CC0 (Protein Data Bank) | yes, `src/pdb/` |
| cormorant-garamond-latin-500-italic.ttf | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files, cormorant-garamond-latin-500-italic.woff2, unpacked to TTF | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1 | yes, `src/fonts/` |
| cormorant-garamond-latin-500-normal.ttf | titles | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, folder files, cormorant-garamond-latin-500-normal.woff2, unpacked to TTF | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1 | yes, `src/fonts/` |
| dejavu.ttf | the "about equal" sign | https://registry.npmjs.org/dejavu-fonts-ttf/-/dejavu-fonts-ttf-2.37.3.tgz, file ttf/DejaVuSans.ttf | `7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954` | Bitstream Vera / public domain (free to share) | yes, `src/fonts/` |
| inter-latin-400-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-400-normal.woff2, unpacked to TTF | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-500-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-500-normal.woff2, unpacked to TTF | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1 | yes, `src/fonts/` |
| inter-latin-600-normal.ttf | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-600-normal.woff2, unpacked to TTF | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1 | yes, `src/fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| uv-x86_64-unknown-linux-gnu.tar.gz | fetches Python 3.13 | https://github.com/astral-sh/uv/releases/download/0.11.32/uv-x86_64-unknown-linux-gnu.tar.gz | `aab924fd522efd06f1c5f3b93a243864fc453132c94b2dc49f1371b528a4b967` | MIT or Apache 2.0 | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/vo.py` | this folder | `a6dde92820816a1fb1c811ac46ff7614f5032715386749f646f6fd3475e6ad76` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound before loudness levelling, made by `src/audio.py` | this folder | `7a943548d376464d945e4e1390a4fa7ff163385804aa5a4136afa100d5d4aabf` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film, copied out of the mp4 | this folder | `e8dcdc0f98812fc36b44017337cf3f0ad01ac2ba39118179800a82f518bc4d48` | made for this film | yes, `audio/` |
| plate00.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `6eafb5704632e38115e0979e8697adac4fe14e72f6b041ff4dfc6a14f95c2e5b` | made for this film | yes, `plates/` |
| plate01.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `97f25d6ffe7e00317d16f66a9ac8abc2a499fcfb31416c834404a2358966e04b` | made for this film | yes, `plates/` |
| plate02.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `851cbaffb7a9f8a32d591237de83b1f56a94c577fd4e5e1f6f19d26bac66ba7b` | made for this film | yes, `plates/` |
| plate03.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `db4e84fc81b03960500c9cd166bff761b1800dfb0030e19f20f36b8423167878` | made for this film | yes, `plates/` |
| plate04.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `0524a3c0cad38b70e5aa8aaf6b6dea3f772ceff01e39ad7e5621f3a998a8348a` | made for this film | yes, `plates/` |
| plate05.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `0658be86baa23fa83b0973ff0d4c5f9c01f0651250308bb8824054c56dcb2765` | made for this film | yes, `plates/` |
| plate06.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `6cc1dd6e3fe8da7e87e5187df97fb72e70f5363e64133a15c6c8c9f038b9c4d2` | made for this film | yes, `plates/` |
| plate07.mkv | skin close-up, made by `src/plates.py` in Blender | this folder | `9721b00a647e97a63c3803a9198af006975ea1f4deaac8095ed3c43d3b1255f8` | made for this film | yes, `plates/` |
| plate08.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `5d97aa88eecebeaf3e38173be6d845dd137d46a7fbb0f069a0c6da314b57ec24` | made for this film | in the second archive |
| plate09.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `1b793f00e8350f4046bd2a13f81a7fa6b3d28d5e6837df5209ce25a8df97361e` | made for this film | in the second archive |
| plate10.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `aebe97ee21df76ba3658f90f217e47dafb92a0b2620e401bcc5de9f07d5c54e4` | made for this film | in the second archive |
| plate11.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `21e485ab1e8fc9c68fb48576c0169e56870bb41099e08f1d3f00a753f99103d0` | made for this film | in the second archive |
| plate12.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `76086310670a40e75534bea6f3209a99c5a734439065b05405c8ec02d40bdc0d` | made for this film | in the second archive |
| plate13.mkv | skin close-up, made by `src/plates.py` in Blender | plates-close-up.tar | `63a3c5303cc7d68da075055cdb0e637aea60480646195b164d2986c3e0926a01` | made for this film | in the second archive |
