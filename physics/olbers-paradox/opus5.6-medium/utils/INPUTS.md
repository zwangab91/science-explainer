# Input files

| File in the archive | What it is | From | Licence |
|---|---|---|---|
| inputs/rocketbox/ | Two people (Male_Adult_02, Female_Child_01) and two standing poses | https://github.com/microsoft/microsoft-rocketbox commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9 | MIT |
| inputs/hygdata_v41.csv.gz | Star catalogue (positions, brightness, colour) | https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv | CC BY-SA 4.0 |
| inputs/earth-blue-marble.jpg | Earth picture (NASA Blue Marble) | npm package three-globe, example/img/earth-blue-marble.jpg | package MIT, picture public domain |
| fonts/ | Cormorant Garamond and Inter | npm packages @fontsource/cormorant-garamond and @fontsource/inter, converted to TTF | SIL Open Font Licence 1.1 |
| audio/narration.flac, audio/mix.flac | The recorded narration and the final sound mix | made by vo.py and audio.py | ours |
| plates/ | The finished Blender stills (numpy half-floats) and the two forest pictures with depth (EXR) | made by bl/*.py | ours |

Not included, because of their size (only needed to record the narration again or to transcribe it):

| File | Download | SHA-256 | Licence |
|---|---|---|---|
| kokoro-v1.0.onnx | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 |
| voices-v1.0.bin | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 |
| sherpa-onnx-whisper-base.en | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | check only | MIT |

SHA-256 of every included input: inputs.sha256. Licence texts: licenses/.
