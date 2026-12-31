# Inputs from elsewhere

All SHA-256 values of included files are in `inputs.sha256`; `setup.sh` checks them.

| File | Used for | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| kokoro-v1.0.onnx | narration | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 | no, setup.sh fetches it; the recording is in audio/vo.flac |
| voices-v1.0.bin | narration, voice af_heart | same release | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 | no, same |
| src/inputs/cmb/*.png | real map of the oldest light, six cube faces | made by src/cube.py from github.com/hannorein/planck_cmb_cubemaps (files N_cmb_planck_inp_1024.png). Source data: ESA/Planck Collaboration, SMICA map, first public release, 2013 (COM_CompMap_CMB-smica_2048_R1.20.fits), with the strip behind the Milky Way filled in | see inputs.sha256 | no licence file is known for that repository; credit ESA and the Planck Collaboration | yes |
| src/inputs/hyg.csv.gz | stars | github.com/astronexus/HYG-Database, hyg/v3/hyg_v38.csv.gz | 9e914eb4544c1d8f4a87e1184bbc5322de1a7d1b9cb3110e870d15bc01c91f9d | CC BY-SA 4.0 | yes |
| src/inputs/hand.glb | thumb | npm @webxr-input-profiles/assets, generic-hand/right.glb | 291790c14f7f88a7f9bd35330c47392ed8e8d395ae6728f4bb7089f1bc1f2b96 | MIT | yes |
| src/fonts/inter-*, cormorant-garamond-* | lettering | npm @fontsource/inter and @fontsource/cormorant-garamond, converted from woff2 to ttf | see inputs.sha256 | SIL OFL 1.1 | yes |
| src/fonts/dejavu.ttf | the sign ≥ | dejavu-fonts.github.io, DejaVuSans.ttf | 7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954 | Bitstream Vera licence | yes |
| src/pictures/*.pic, hall-pictures.tar | finished Blender pictures of this film | made by src/bl/*.py | see inputs.sha256 | own work | yes |

Whisper base.en (github.com/k2-fsa/sherpa-onnx, release asr-models, MIT) was used only to proof-listen (src/asr.py).
Everything else (tea hall, teapot, orange, telescope, mountains, Milky Way glow, music, sounds) is made by the code here.
