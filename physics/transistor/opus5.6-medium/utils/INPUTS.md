# Inputs

Everything else in the film (electrons, energy hills, gates, crystal, chip pattern, sand, phone, music, sound effects) is made by the code in `src/`.
No photographs, scanned objects or downloaded textures were used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| Fraunces, weights 400 and 600 | titles, numbers | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files | `e846098bbf59813b2859e50a67d34a7b0b0f46ae31ab37243aab374c4dfe9730` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| Fraunces-SemiBold.ttf | shape of the glowing words in the sand (Blender still) | fraunces-latin-600-normal.woff2 of the package above, converted to TTF with fonttools | `23b54d68bdf4a22a21e0cb496f1a2fc161605c2e60915bfa6fb5c4bc0f6f1172` | SIL OFL 1.1 | yes, `fonts/` |
| Inter, weights 400 and 500 | labels, captions | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files | `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Chrome for Testing terms | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| Blender 5.3.1 (Python package bpy) | still pictures of sand, phone and chip | https://pypi.org/project/bpy/5.3.1/ | checked by pip | GPL | no, `BLENDER=1 bash setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `574cf52c48bbcea99366751ce399e56057d9651a0ebb9c227753c7056e25c18d` | made for this film | yes, `audio/` |
| final-mix.flac | sound before the final loudness step, made by `src/audio.py` | this folder | `d33ceddc17c811816cc9a71af44853054bdd53967a009193c46a49920499f5cd` | made for this film | yes, `audio/` |
| film-sound.m4a | the sound stream of the published film | this folder | `2a1ab9fb2599e6ffa9d6775d9a242659c1d6b32a295e9656d37a2ae3e6a10cc8` | made for this film | yes, `audio/` |
| Blender stills and their depth maps | sand, phone, title, chip | made by `src/bl/` and `src/disp.py` | in `inputs.sha256` | made for this film | yes, `src/pl/` |
| solved transistor and electron paths | energy hills, moving electrons | made by `src/device.py`, `tab.py`, `and.py`, `sim.py` | in `inputs.sha256` | made for this film | yes, `src/out/`, `src/app/d/` |
