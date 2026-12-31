# Input files

No photographs, recordings, stock music or outside 3D models are used. Everything seen and heard is made by the scripts here, except:

| File | Used for | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Instrument Serif, Inter | lettering | npm @fontsource packages, versions in src/web/package-lock.json | in package-lock.json | SIL Open Font License 1.1 | no, npm ci |
| three.js 0.180.0 | 3D drawing | npm | in package-lock.json | MIT | no, npm ci |
| playwright-core 1.66.1 | drives the browser | npm | in package-lock.json | Apache 2.0 | no, npm ci |
| kokoro-v1.0.onnx, voices-v1.0.bin | narrator (voice af_heart) | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh all |
| sherpa-onnx-whisper-base.en | proofreading the voice only | github.com/k2-fsa/sherpa-onnx, release asr-models | in setup.sh | MIT | no, setup.sh all |
| Chrome headless shell 159.0.8154.112 | renderer | storage.googleapis.com/chrome-for-testing-public | in setup.sh | BSD and others | no, setup.sh |

Made by the scripts and included, so a plain build need not repeat them: wood and plaster textures (tex.py), all simulations and the heart shape (src/web/sim), the narration and the sound mix (recorded/).
