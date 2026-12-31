# Inputs

Everything else in the film (boats, river, trees, interferometer, light waves, stripes, charts, ships, music, sound effects) is made by the code in `src/` and `sound/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| earth_day_4096.jpg | Earth by day | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/planets/earth_day_4096.jpg (three.js tag r188) | `cd7712d3e891425d9948ea5ac18d3bb1e7e834ea038188587897e689a7b35d0f` | Solar System Scope, CC BY 4.0 (resized and merged by the three.js authors) | yes, `textures/` |
| earth_night_4096.jpg | city lights | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/planets/earth_night_4096.jpg (three.js tag r188) | `17a868f79c7be40fa1f557e6114d7889d907f18f7a3fce51f33b0b830ef50242` | Solar System Scope, CC BY 4.0 (resized and merged by the three.js authors) | yes, `textures/` |
| earth_bump_roughness_clouds_4096.jpg | Earth relief, sea mask and clouds | https://raw.githubusercontent.com/mrdoob/three.js/r188/examples/textures/planets/earth_bump_roughness_clouds_4096.jpg (three.js tag r188) | `0796f4211c209d1afe9e26a06a283cdc21434430a780a25457b2417568a8591e` | Solar System Scope, CC BY 4.0 (resized and merged by the three.js authors) | yes, `textures/` |
| InterDisplay-Regular.otf | all lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `42263268dce7a1217d590dd44675fa624438cc767b3c37e9a149f2a40c406ca0` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-Medium.otf | all lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `cf438d4cd4979fda59150c773af3381d5b18627826672234846722bb6d06b86c` | SIL OFL 1.1 | yes, `fonts/` |
| InterDisplay-SemiBold.otf | all lettering | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `12aec2b9f93d2c7a977dad5dac3427516b15e7041b578052b0aba9f9a9b0774f` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Regular.otf | fallback for characters Inter Display lacks | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `be6d709dcb730ddaf050cbdae6fe89bd56d5d14dc66885639bbf6f06bd03521b` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-Medium.otf | fallback for characters Inter Display lacks | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `1e65171fccd6f445b7742728454620ec2867356c849af78e71bf2c4f0e3d97ba` | SIL OFL 1.1 | yes, `fonts/` |
| Inter-SemiBold.otf | fallback for characters Inter Display lacks | Ubuntu 24.04 package fonts-inter 4.0+ds-1 (project: https://github.com/rsms/inter) | `bd68706b7bf8b3c580ae57685a2116bb1704b3a9998309ccfec7cd486f8a593e` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| puppeteer-core 26.3.0 | runs Chrome from a script | https://registry.npmjs.org/puppeteer-core/-/puppeteer-core-26.3.0.tgz | `18f5b7f5574b916b8a88cf5913682ac928a672a119a80063570cb132aba01fb7` | Apache 2.0 | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | the recorded voice (24-bit copy, for listening) | this folder | `5c13cd2abd72718c8618d60e9cd610777be16dbc85dc8439f424ee48c79402e3` | made for this film | yes, `audio/` |
| final-mix.flac | the finished sound, used by `build.sh` | this folder | `29fadb3c4276bb3e453f57967a079f2aa2b992eb52339a2e981259fe1461eec1` | made for this film | yes, `audio/` |
| final-mix.m4a | the same sound as compressed in the published film, used by `build.sh` | this folder | `d4809367d91ea66d15abeaaee496eba9ed586dd754bc7e3c9c0092a89ade1ccd` | made for this film | yes, `audio/` |
| timeline_first_cut.json | start times of the lines kept from the first cut | this folder | `7e32962764a10882de0ee466c5691e4086142c7fa124e7bd3ae885fa71afa165` | made for this film | yes, `sound/` |
