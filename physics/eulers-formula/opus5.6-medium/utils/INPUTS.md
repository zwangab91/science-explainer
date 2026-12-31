# Input files

| File (under src/) | Used for | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| web/m/walker.glb | the walker, with four recorded movements, made by walker.py | github.com/microsoft/Microsoft-Rocketbox, commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9: Male_Adult_18, m_idle_neutral_01, m_walk_neutral_01, m_run_slow_01, m_run_neutral_01 | ceb6a89d7be3a7cc2613a8a063a40768e2d07bbae37fef85d23d8905a9a054c1 | MIT | finished model yes; original files no, setup.sh all |
| web/fonts/KaTeX_Main-Regular.ttf | formulas | npm package katex 0.16.22, dist/fonts/ | d0332f52868370fd83ae7fa46470f90c8f2eab2fcf12bc4f88080b340c95a830 | MIT package, fonts under SIL OFL 1.1 | yes |
| web/fonts/KaTeX_Math-Italic.ttf | formulas | same | 08ce98e51b04d58945a301e639e02b6998af29fdfd61a7b8afdd07bbfc479d4a | same | yes |
| web/fonts/cormorant-garamond-latin-600-normal.ttf | title | npm @fontsource/cormorant-garamond, converted to TTF | 1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa | SIL OFL 1.1 | yes |
| web/fonts/cormorant-garamond-latin-500-italic.ttf | title | same | cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64 | same | yes |
| web/fonts/inter-latin-500-normal.ttf | labels | npm @fontsource/inter, converted to TTF | 4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862 | same | yes |
| web/fonts/inter-latin-600-normal.ttf | labels | same | 8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26 | same | yes |
| three.js 0.180.0, playwright-core 1.66.1 | 3D drawing, driving the browser | npm | in web/package-lock.json | MIT, Apache 2.0 | no, npm ci |
| kokoro-v1.0.onnx, voices-v1.0.bin | narrator (voice af_heart) | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh all |
| sherpa-onnx-whisper-base.en | proofreading the voice only | github.com/k2-fsa/sherpa-onnx, release asr-models | in setup.sh | MIT | no, setup.sh all |
| Chrome headless shell 159.0.8154.112 | renderer | storage.googleapis.com/chrome-for-testing-public | in setup.sh | BSD and others | no, setup.sh |

Everything else is made by the scripts: snow, firs, fire, sky, chair, guitar, bulb (world.js, film.js, side.js), music and effects (audio.py).
