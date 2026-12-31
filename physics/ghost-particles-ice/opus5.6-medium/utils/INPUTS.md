# Inputs

Everything else in the film (the Pole, the sensor, the ice, the drill, the particles, the galaxy, music, sound effects) is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| `src/phys/icecube.geo` | positions of the 5,160 sensors, in every detector scene | https://raw.githubusercontent.com/Harvard-Neutrino/prometheus/main/resources/geofiles/icecube.geo (main branch, fetched 31 December 2026) | `07f4506e4bffdd7170c436a419a2422d5b3162545e4807dc15606e2fed22e159` | LGPL 2.1 (`licenses/Prometheus-LGPL-2.1.txt`) | yes |
| `src/app/tex/earth-blue-marble.jpg` | the Earth at 0:35 and 2:43 | https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, file example/img/earth-blue-marble.jpg | `f3f91e71ce2784a75ed2f73ad60f57a33f6dc7b8567b2cf750e81918d275259d` | MIT package; picture believed to be NASA Blue Marble, public domain | yes |
| `src/app/tex/clouds.png` | clouds on the same Earth | https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, file example/clouds/clouds.png | `b4e9830cfd1a64f796ce1a9c9dcd7a8054183bc563f03d6bbe1327bdad07a868` | MIT package; origin of the picture not stated there | yes |
| `src/app/tex/doms.json` | sensor positions, ready to draw | made by `src/phys/light.py` | `a7d6b29950e69001e08545f7222064996f9a3a7dd8c1d58e3a0f3175c1e0578f` | made for this film | yes |
| `src/app/tex/muon.json` | which sensor fires when, example muon | made by `src/phys/light.py` | `2f1514a08a92e774a499db9b37e44378b8d0a87f66d6dc792f3db4dc9dac2f10` | made for this film | yes |
| `src/app/tex/muon.bin` | paths of light, example muon | made by `src/phys/light.py` | `65d348a3f6862188ac774f7f96787398e32b7167e95770cb542911402f376171` | made for this film | yes |
| `src/app/tex/bert.json` | same, Bert | made by `src/phys/light.py` | `9311c19c83be263abe5b60e5e8f357414ab001878977240cac07e17ec6f6e4a7` | made for this film | yes |
| `src/app/tex/bert.bin` | same, Bert | made by `src/phys/light.py` | `dfee54c453413bb72246d0e3765d0f8dcc6a5ed37a931a2f11c7f89666353f3f` | made for this film | yes |
| `src/app/tex/ernie.json` | same, Ernie | made by `src/phys/light.py` | `40be37eba909af596ad75e6d763d2888bffa7135d5d91d870a6ec3b735084604` | made for this film | yes |
| `src/app/tex/ernie.bin` | same, Ernie | made by `src/phys/light.py` | `2a68c3a3e360d999f7e3ea40030b682fec9b5ecfcf1d2c8068199ffacc00bb15` | made for this film | yes |
| `src/app/tex/sky.bin` | dots of the sky map | made by `src/phys/sky.py` | `19e3cb47bb200f56509ed2373a253f6dd7a0823679972bd56dd2c79b702a6d62` | made for this film | yes |
| `src/app/tex/skyz.bin` | glow of the sky map | made by `src/phys/sky.py` | `b325c0badb1557eb3bb52b953f39718d8c90d66a0e62bda179a8469e306d3d64` | made for this film | yes |
| `audio/narration.flac` | the voice | made by `tts.py` | `a9290cfe39d326f37f50838fb36ddf19cd5413a5fe28ed21a13bac215989491d` | made for this film | yes |
| `audio/mix.flac` | voice, music and effects before the last level setting | made by `audio.py` | `cf2f8e945b173ee01e89c3ef2aa10b8034166074e25ed3ff029332ed61e31891` | made for this film | yes |
| `audio/final-mix.m4a` | the published film's own compressed sound | copied from the film | `720b7dba7fd9a9739c1c7ec264e585945180da7eda861d2d10b0638a7ca06a8d` | made for this film | yes |
| `audio/subtitles.srt` | captions | made by `srt.py` | `9a36c0c8e6c673eac914ace8002b64ab30b85bf2d1b2e048dd50b2d06903beaa` | made for this film | yes |
| Fraunces 6.0.3 (npm @fontsource/fraunces) | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz | pinned in `src/app/package-lock.json` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| Inter 6.0.2 (npm @fontsource/inter) | small labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz | pinned in `src/app/package-lock.json` | SIL OFL 1.1 | no, `setup.sh` fetches it |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | pinned in `src/app/package-lock.json` | MIT | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | the voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| voices-v1.0.bin | the voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-headless-shell-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Google Chrome terms | no, `setup.sh` fetches it |
