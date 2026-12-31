# Input files

| File (under src/) | Used for | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| web/tex/earth-blue-marble.jpg | Earth | npm package three-globe 2.45.7, example/img/ | 228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01 | MIT package, NASA imagery | yes |
| web/tex/earth-night.jpg | city lights | same | 355ab23dd1323315b393d7b91dd2d7ee223a1cbaaba2b48dc72ba90d371ced24 | same | yes |
| web/tex/earth-topology.png | Earth relief | same | 839b12da2e4dd346b256cebae72e10c479a102c8980a22084c41275e4b9a0e12 | same | yes |
| web/tex/earth-water.png | sea shine | same | 3a8132db56aac4e64e7fcbf2928ee970c075ac6a96b38798d0bb8be82836a4d3 | same | yes |
| web/tex/earth_clouds_1024.png | clouds | github.com/mrdoob/three.js, tag r180, examples/textures/planets/ | 7d3b82ef6b3feb506fc06f02a744aed3d864e23e7417075005f4082a7ff935a4 | MIT repository | yes |
| web/m/people.glb | seven visitors, posed by people.py | github.com/microsoft/Microsoft-Rocketbox, commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9: Female_Adult_05, Female_Adult_09, Male_Adult_03, Male_Adult_07, Male_Adult_18, Business_Female_02, Female_Child_01 and six idle animations | abe5076fa22243c147c1e04961d0d6f414d246e9c42ad549ab79e9098b3f5069 | MIT | finished model yes; original files no, setup.sh all |
| web/fonts/cormorant-garamond-latin-600-normal.ttf | titles | npm @fontsource/cormorant-garamond, converted to TTF | 1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa | SIL Open Font License 1.1 | yes |
| web/fonts/cormorant-garamond-latin-500-italic.ttf | titles | same | cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64 | same | yes |
| web/fonts/inter-latin-500-normal.ttf | labels | npm @fontsource/inter, converted to TTF | 4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862 | same | yes |
| web/fonts/inter-latin-600-normal.ttf | labels | same | 8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26 | same | yes |
| web/fonts/inter-ext.ttf | not used by the final cut | same | 73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c | same | yes |
| three.js 0.180.0 | 3D drawing | npm | in web/package-lock.json | MIT | no, npm ci |
| kokoro-v1.0.onnx, voices-v1.0.bin | narrator (voice af_heart) | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh all |
| sherpa-onnx-whisper-base.en | proofreading the voice only | github.com/k2-fsa/sherpa-onnx, release asr-models | in setup.sh | MIT | no, setup.sh all |
| Chrome headless shell 159.0.8154.112 | renderer | storage.googleapis.com/chrome-for-testing-public | in setup.sh | BSD and others | no, setup.sh |

Made by the scripts here: wood and sand textures (tex.py), the hall and its light (hall.py, bake.py, pack.py), music and effects (audio.py).
