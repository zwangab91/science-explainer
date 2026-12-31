# Inputs

No pictures, footage, music or data sets were downloaded for this film. Everything seen and heard is made by the code in `src/`,
apart from the font and the voice model below. The simulated sky and galaxies start from published Planck 2018 values typed into `src/phys.py`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fonts/Jost-wght.ttf | title and all labels | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/jost/Jost%5Bwght%5D.ttf | `6343b70971000b04c5d401c96ae08ce371086135e999d5e1e1413039c0213076` | SIL OFL 1.1 (`licenses/Jost-OFL.txt`) | yes |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| Python packages | everywhere | PyPI, exact versions in `requirements.txt` | not listed | each package's own open licence | no, `setup.sh` fetches them |
| audio/lines/*.flac | recorded narration, 29 lines, made by `src/tts.py` | this folder | see `inputs.sha256` | made for this film | yes |
| audio/mix.flac | finished mix, made by `src/music.py` | this folder | `3ac7eb7495f687c1fd30bd5647946199b00f760fafb6b14ef755de3414977ff4` | made for this film | yes |
| data/atoms.npz | atom motion in the jars, made by `src/atoms.py` | this folder | `8a37a87df0b6de9a666658dbb77b53c5f28cc53d3876de230d8a22147e6b968c` | made for this film | yes |
| data/timing.json | start and end of every narration line, made by `src/tts.py` | this folder | `73f1f5ed673ed1e1c5480c6a9ba67286f13b5e25aa87aa33ae1b3ddea732dec6` | made for this film | yes |
