# Inputs

Everything else in the film (tree, grass, apple, phone, rooms, map, clocks, satellite, black hole, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth-blue-marble.jpg | Earth by day | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `src/tex/` |
| earth-night.jpg | Earth by night | same package, example/img | `355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24` | MIT package; picture believed to be NASA city lights, public domain | yes, `src/tex/` |
| earth-water.png | shine of the oceans | same package, example/img | `3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3` | MIT package | yes, `src/tex/` |
| earth-topology.png | loaded with the Earth, not visible | same package, example/img | `839b12da2e4dd346b256cebae72e10c479a102c8980a22084c41275e4b9a0e12` | MIT package; origin of the picture not stated there | no, `setup.sh` copies it from the package |
| clouds.png | clouds of the Earth | same package, example/clouds | `35c46d8b29651a99e482401f33ed752bf4625837435fb3a89bb0032f72b88a3a` | MIT package; origin of the picture not stated there | no, `setup.sh` copies it from the package |
| moon.jpg | the Moon | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/planets/moon_1024.jpg | `fcb0f1f5548e6e18d40063dd55c6aacd3daedf2407b181dab85b61e22bf9fe57` | three.js repository is MIT; origin of the picture not checked | no, `setup.sh` fetches it |
| wood.jpg | table top | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/hardwood2_diffuse.jpg | `3986fe3bd7d3c24b18e7da17ae72bbef9385dbc355c931c52a04dbfe1412c802` | three.js repository is MIT; origin of the picture not checked | no, `setup.sh` fetches it |
| stars1919.json | stars around the Sun in the 1919 eclipse | made by `src/stars1919.py` from the HYG star catalogue v4.1, https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv | `304dbc10a5610a3a93dc1f316ee04c223af4afdb8071d28dbde5beb80a3e5b9b` | CC BY-SA 4.0 (HYG Database, David Nash, astronexus); this extract is under the same licence | yes, `src/` |
| hygdata_v41.csv | only to remake stars1919.json | address above (33.9 MB) | `d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd` | CC BY-SA 4.0 | no, see BUILD.md |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | pinned in `src/package-lock.json` | MIT | no, `setup.sh` fetches it |
| Inter-Medium.otf | phone screen and spare | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Regular.otf | phone screen and spare | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-SemiBold.otf | phone screen and spare | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | captions, labels, title | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Regular.otf | captions, labels, title | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `42263268dce7a1217d590dd44675fa624438cc767b3c37e9a149f2a40c406ca0` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-SemiBold.otf | captions, labels, title | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `12aec2b9f93d2c7a977dad5dac3427516b15e7041b578052b0aba9f9a9b0774f` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` and `src/tts2.py` | this folder | `667abb684f5169186da8bf8ff8cf711a4f3dd904d43de63c9df8d92eaf6e0384` | made for this film | yes, `audio/` |
| final-mix.flac | sound before loudness correction, made by `src/audio.py` | this folder | `3be38d8e83846787e94b9955e6f5ee87961026f4a1db6ba0259da42560bea726` | made for this film | yes, `audio/` |
