# Input files

SHA-256 of every included file is in inputs.sha256 (checked by setup.sh).

| File | Where used | Download address | Check | Licence | Included |
|---|---|---|---|---|---|
| Child on the swing: Female_Child_01 (fbx, textures) and clip f_sit_chair_idle_neutral_01.max.fbx | bl/meadow.py, from ext/rb/ | github.com/microsoft/microsoft-rocketbox | git commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9 | MIT | no (setup.sh fetches it; needed only for REMAKE=1) |
| Parent: leo.fbx and textures (Rocketbox male adult m022), idle clip m_idle.fbx | bl/meadow.py, inputs/leo/ | same library | inputs.sha256 | MIT | yes |
| Eight walking adults baked to 32 poses: p0 to p7 .bin/.png, people.json | bl/bridge.py, inputs/people/ | same library, baked for the film on lasers | inputs.sha256 | MIT | yes |
| kokoro-v1.0.onnx (voice model) | vo.py, ext/kok/ | github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0 | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 | no (setup.sh) |
| voices-v1.0.bin | vo.py, ext/kok/ | same release | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 | no (setup.sh) |
| Whisper base.en (only to proofread the narration with asr.py, not needed for the film) | asr.py, ext/kok/ | github.com/k2-fsa/sherpa-onnx, release asr-models, sherpa-onnx-whisper-base.en.tar.bz2 | not pinned | MIT | no |
| Inter and Cormorant Garamond | film.py, src/fonts/ | npm @fontsource/inter, @fontsource/cormorant-garamond | inputs.sha256 | SIL OFL 1.1 | yes |
| DejaVu Sans | film.py, src/fonts/ | Ubuntu package fonts-dejavu-core | inputs.sha256 | Bitstream Vera licence | yes |

Everything else (glass, meadow, tree, pendulums, bridges, skyline) is modelled in code. The rendered pictures (plates/) and the recorded narration and mix (audio/) are this film's own work.
