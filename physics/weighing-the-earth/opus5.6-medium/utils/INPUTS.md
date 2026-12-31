# Input files

| File (under src/) | Used for | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| in/rocketbox/b04.fbx | Cavendish's body | github.com/microsoft/Microsoft-Rocketbox, commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9, Assets/Avatars/Professions/Business_Male_04/Export/Business_Male_04.fbx | eb550af41c5a3db4218a22fed0f0c2033387152fd526c86a2d7a5663703125df | MIT | yes |
| in/rocketbox/b07.fbx | his head | same commit, Business_Male_07/Export/Business_Male_07.fbx | efe9d0cda6fa6f9c8365e026d9cda1dbbd8903b624b56fee77027efcd3c9ad5b | MIT | yes |
| in/rocketbox/m015_body_color.tga | cloth folds, hands | same commit, Business_Male_04/Textures/ | cb5e2a26dbd67f2ebe4cae00c204d5740f17c3eeec3dd1376568df9f26f49ba6 | MIT | yes |
| in/rocketbox/m015_body_normal.tga | cloth relief | same | 00772b8335ca947db9ef0aaeb839ff3289cfc6b3b4667d7205f964df59069fc3 | MIT | yes |
| in/rocketbox/m018_head_color.tga | face | same commit, Business_Male_07/Textures/ | 2e25f8fd67c914a5c01ace3768b78584a778344793ac63982b33ac6e86f1eff2 | MIT | yes |
| in/rocketbox/m018_head_normal.tga | face relief | same | 23fad7841cbb211a2da20477c3016722af1dfca24407e2bd5a34db5b4496d87e | MIT | yes |
| web/tex/earth-blue-marble.jpg | Earth | npm package three-globe 2.45.7, example/img/ | 228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01 | MIT package, NASA imagery | yes |
| web/tex/earth-topology.png | Earth relief | same | 839b12da2e4dd346b256cebae72e10c479a102c8980a22084c41275e4b9a0e12 | same | yes |
| web/tex/earth-water.png | sea shine | same | 3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3 | same | yes |
| web/tex/earth_clouds_1024.png | clouds | github.com/mrdoob/three.js, tag r180, examples/textures/planets/ | 7d3b82ef6b3feb506fc06f02a744aed3d864e23e7417075005f4082a7ff935a4 | MIT repository | yes |
| web/tex/moon_1024.jpg | Moon | same | fcb0f1f5548e6e18d40063dd55c6aacd3daedf2407b181dab85b61e22bf9fe57 | same | yes |
| web/m/schie.bin | ground around Schiehallion | s3.amazonaws.com/elevation-tiles-prod/terrarium, zoom 12, nine tiles (get_terrain.py) | f2ad7a7ef956c389335b3702f23914db22fb703c10b375e1bab2e6577f7ea2f7 | open data, see registry.opendata.aws/terrain-tiles for the attribution list | yes |
| Libre Caslon Text and Display | lettering | npm @fontsource packages, versions in web/package-lock.json | in package-lock.json | SIL Open Font License 1.1 | no, npm ci |
| three.js 0.180.0 | 3D drawing | npm | in package-lock.json | MIT | no, npm ci |
| kokoro-v1.0.onnx, voices-v1.0.bin | narrator (voice af_heart) | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh all |
| sherpa-onnx-whisper-base.en | proofreading the voice only | github.com/k2-fsa/sherpa-onnx, release asr-models | in setup.sh | MIT | no, setup.sh all |
| Chrome headless shell 159.0.8154.112 | renderer | storage.googleapis.com/chrome-for-testing-public | in setup.sh | BSD and others | no, setup.sh |

Made by the scripts here: all other textures (tex.py), the shed and its light maps (shed.py, lmpack.py), the finished figure (man.py), music and effects (audio.py).
