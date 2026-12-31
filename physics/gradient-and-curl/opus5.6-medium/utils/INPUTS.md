# Inputs

Everything else in the film (mountain, river, whirlpool, magnet, city, staircase, music, sound effects) is made by the code in `src/`. No photographs, textures, video clips or video generation model were used.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Corm.ttf (Cormorant Garamond, variable weight) | title and closing line | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf | `b20b7d9626dd956b2c5e558692ad328b1f19e3275e2782db4fa07670d83f35e0` | SIL OFL 1.1 | yes, `fonts/` |
| Inter.ttf (Inter, variable weight) | labels | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/inter/Inter%5Bopsz,wght%5D.ttf | `29160a80ff49ddcab2c97711247e08b1fab27a484a329ce8b813d820dc559031` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| sherpa-onnx-whisper-base.en.tar.bz2 | optional check that the speech is clear; not used to make the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | `475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542` | MIT (Whisper) | no, `SPEECH=1 ./setup.sh` fetches it |
| narration/*.flac | one file per spoken line, made by `src/tts.py` | this folder | in `inputs.sha256` | made for this film | yes, `audio/` |
| final-mix.flac | voice, music and effects, made by `src/audio.py` | this folder | in `inputs.sha256` | made for this film | yes, `audio/` |
| subtitles.srt | captions, made by `src/srt.py` | this folder | in `inputs.sha256` | made for this film | yes, `audio/` |
