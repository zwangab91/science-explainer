# Inputs

There are no pictures, 3D models, recordings or data files from elsewhere. Everything seen and heard is made by the code in `src/`, with these pieces:

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| jost-latin-300-normal.woff2 | all lettering | https://registry.npmjs.org/@fontsource/jost/-/jost-6.0.1.tgz, folder files | `b37daec428431e128d4bf17069763ea914e48ad124be98085afef1ca2a199cf7` | SIL OFL 1.1 | yes, `fonts/` |
| jost-latin-400-normal.woff2 | all lettering | same package | `9e0fb8dce108cb25b1b4c650f30bd50d9cade983dffb845e703521d59d6adb81` | SIL OFL 1.1 | yes, `fonts/` |
| jost-latin-500-normal.woff2 | all lettering | same package | `6f2563b5f42585660f8477e15d59fb03b2e58908dc312179f8e630d8a199fca4` | SIL OFL 1.1 | yes, `fonts/` |
| three.js 0.188.0 | 3D drawing | https://registry.npmjs.org/three/-/three-0.188.0.tgz | `6a831e501974e52888e996ef7f02dd6e4d964e469717f3171249a14049d8b8d9` | MIT | no, `setup.sh` fetches it |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |
| chrome-linux64.zip | draws every frame | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-linux64.zip | `6b10f4a9d82f26bff4c2ad4884f3ff955245de7cd8c9ec0745eee485fdd2f4eb` | Google Chrome terms | no, `setup.sh` fetches it |
| narration.flac | voice track, made by `src/tts.py` | this folder | `23555bea3ee3c56477229e53f7abe21a16d16f8032eff601ba46e0bb6ac7fa77` | made for this film | yes, `audio/` |
| final-mix.flac | finished sound, made by `src/score.py`, the loudness commands in `build.sh` and `src/intro.py` | this folder | `5954b89fb3c230228eada74d18beeab2b0ca7bab2cde0ac8bf34e8c832b1794b` | made for this film | yes, `audio/` |
| subtitles.srt | published captions, made by `src/srt.py` (for comparison) | this folder | `85afe855c4a62034ef5450ddb46fa8cb67b301115dbe3dc20db37bba19c5c9c0` | made for this film | yes, `audio/` |

The other npm packages (esbuild, puppeteer-core and what they need) are pinned with checksums in `src/web/package-lock.json`, the Python ones in `requirements.txt`.

## Measured numbers typed into the code

These are in `src/physics.py`, which calculates every curve and gauge from them.

| Numbers | Source |
|---|---|
| Strong coupling at the Z mass, 0.1180 | Particle Data Group average |
| Ten measured strengths from 7.4 to 77.5 GeV | H1 collaboration, https://arxiv.org/abs/1709.07251 |
| Five measured strengths from 103 to 1,600 GeV | CMS collaboration, https://arxiv.org/abs/2412.16665 |
| Pull between a quark and an antiquark (r0 = 0.4547 fm, r0√σ = 1.077) | TUMQCD lattice calculation, https://arxiv.org/abs/2206.03156 |
| Distance at which the cord breaks, 1.22 fm, and a second value of the pull | Bulava et al., https://arxiv.org/abs/1902.04006 |
| Electric strength at the Z mass, 1/128.936 | calculation with measured inputs; running confirmed at LEP, https://arxiv.org/abs/hep-ex/0601045 |
