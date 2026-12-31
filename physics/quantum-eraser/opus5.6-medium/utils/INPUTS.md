# Inputs

Everything the film uses that was not written for it. `setup.sh` downloads the items marked "no" and checks each one against the SHA-256 below (npm packages against the checksums in `src/web/package-lock.json`).

| File | Where it is used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| three.js 0.188.0 | all 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `39285d39d35cc2200d6f702a4ecdd72289ee905fdc47efee823b3b254221e25d` | MIT (`licenses/three-MIT.txt`) | no |
| Fraunces 6.0.3 (`fraunces-latin-500-normal.woff2`) | title and headings | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz | package `e846098bbf59813b2859e50a67d34a7b0b0f46ae31ab37243aab374c4dfe9730`, font file `66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3` | SIL OFL 1.1 (`licenses/Fraunces-OFL.txt`) | no |
| Inter 6.0.2 (`inter-latin-500-normal.woff2`, `inter-latin-600-normal.woff2`) | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz | package `e94234968678d0e7497ad748ed703996ec1a10f794e23c134b2dcfdf161e55a0`, font files `7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865`, `0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809` | SIL OFL 1.1 (`licenses/Inter-OFL.txt`) | no |
| puppeteer-core 26.3.0 | drives the browser | https://registry.npmjs.org/puppeteer-core/-/puppeteer-core-26.3.0.tgz | in `package-lock.json` | Apache 2.0 | no |
| Chrome headless shell 159.0.8154.112 | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | Chromium's BSD-style licence and those of its parts | no |
| Node.js 22.24.0 | only if `node -v` is not v22 | https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz | `041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463` | MIT | no |
| Terrain Tiles, zoom 11, 84 tiles around Tenerife and La Palma | real shape of the islands (`src/dem.py`) | https://s3.amazonaws.com/elevation-tiles-prod/terrarium/11/{x}/{y}.png | one line per tile in `elevation-tiles.sha256` | open data; credit the sources listed at https://github.com/tilezen/joerd/blob/master/docs/attribution.md | no, but the finished terrain is: `src/web/dem.bin`, `src/web/dem.json` |
| Kokoro voice model `kokoro-v1.0.onnx` | narration, only for `REMAKE=1` | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no |
| Kokoro voices `voices-v1.0.bin` (voice `af_heart`) | narration, only for `REMAKE=1` | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no |
| Whisper base.en for sherpa-onnx | optional check of the spoken words, not part of the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | `475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542` | MIT | no |
| Python packages | narration, sound, physics | https://pypi.org, versions in `requirements.txt` | not pinned by checksum | each package's own | no |

The music and sound effects are calculated in `src/synth.py`, `src/audio.py` and `src/mixdown.py`. No sound samples, stock pictures or video-generation models were used.

## Made for the film and included

Checksums for these are in `inputs.sha256`, except the captions.

| File | What it is |
|---|---|
| `audio/narration.flac` | the recorded narration, 24 kHz, lossless |
| `audio/final-mix.flac` | narration, music and effects after loudness, 48 kHz, 24-bit, lossless |
| `audio/film-sound.m4a` | the compressed sound track copied from the published film |
| `audio/subtitles.srt` | the captions |
| `src/web/cues.json` | the start, end and words of each narration line; the pictures follow these times |
| `src/web/dots.json` | the calculated landing place and twin result of each dot |
