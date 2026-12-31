# Inputs

Everything else in the film (cockpit, astronaut, ship, city, rain, waves, soft Milky Way glow, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| hyg.csv | positions, brightness and colors of 99049 stars | https://raw.githubusercontent.com/astronexus/HYG-Database/c7f7f883fe678cc7680169a50ccd7dcc49b060ce/hyg/CURRENT/hygdata_v41.csv | `d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd` | CC BY-SA 4.0 | no (33 MB), `setup.sh` fetches it |
| ngp.fits, sgp.fits | measured interstellar dust (Schlegel, Finkbeiner & Davis 1998), north and south | https://raw.githubusercontent.com/kbarbary/sfddata/7a5fe7fadf086561ba4748756e59a4c51d0ec632/SFD_dust_4096_ngp.fits and SFD_dust_4096_sgp.fits in the same folder | `50b6aaad0b880762d0fd081177802dcc17c39d7044a410dd5649e2dfd0503e97`, `84891a59054adab44a7be54051e4dcf0e66e3f13eee0d845ce3739242f553b83` | none stated there | no, `setup.sh` fetches them |
| wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits | the real microwave sky (NASA WMAP, 7-year W band, reduced) | https://raw.githubusercontent.com/healpy/healpy/b98650e31f3ee854127a59f56b3ab4ffad85b899/test/data/wmap_band_iqumap_r9_7yr_W_v4_udgraded32.fits | `6a048d351b78064e327a05b4fc73c4cfbab159ad8e39cfd21416bb4094ce2152` | NASA data; the healpy package is GPL 2 | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| bpy 5.3.1 | Blender as a Python module: 3D stills, and reading them | https://files.pythonhosted.org/packages/7a/ab/b8de75a117ccd13cb5affb61276cbd9bb80bc7009bec7d30ea810f2bc34e/bpy-5.3.1-cp313-cp313-manylinux_2_28_x86_64.whl | `840909a6f9295f38a9316372300cf2c98aa27831e1a75bf9e94d41c786c01177` | GPL 3 | no, `setup.sh` fetches it with pip |
| InterDisplay-Light.otf | on-screen text | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `15ffcace125a2efd9cad65b5ca7a9f507e57a1e4d001c07353d3f45ec5e63f0a` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | on-screen text | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Thin.otf | on-screen text | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `635ca2fcfbc6d9e8b25162590d47adc2d2407050d2712dcb2899fa9008ac9ebc` | SIL OFL 1.1 | yes, `fonts/` |
| cp_in.exr, cp_soft.exr, cp_hard.exr, ship.png, 37 astro_*.png | cockpit, ship and astronaut, made by `src/cockpit.py` and `src/sprites.py` | this folder | in `inputs.sha256` | made for this film | yes, `data/blender/` |
| cues.json | start and end of every sentence, made by `src/tts.py` | this folder | `864cd379526205a022d6b6b33308ab3ffd265d704d45fb65b754a0c9f2099d71` | made for this film | yes, `data/` |
| narration.flac | voice track, made by `src/tts.py` | this folder | `9c185cfbdd3e04f52feb946763f1046c3e658cc91273db99f660e81467db7169` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound before loudness adjustment, made by `src/card.py` and `src/music.py` | this folder | `ee2bbfde4840b6a3072f4c2a930411d904fa9fc9351411e6450bb257334a736c` | made for this film | yes, `audio/` |
