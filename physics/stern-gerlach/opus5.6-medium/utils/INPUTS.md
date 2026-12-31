# Inputs

No photographs, stock footage, 3D models or video-generation model were used. Everything on screen is drawn by the code in `src/`.

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| fraunces-latin-600-normal.woff2 | titles and large captions | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz | 7d87ec174b20afa4233551d6451f52e50b6e52dcfa7d05d2dbd825e135c197eb | SIL OFL 1.1 | yes, in `fonts/` (the build uses the npm copy) |
| fraunces-latin-400-normal.woff2 | captions | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz | 1a95c6de23c78235c5b8fb9c7dc5dfe48e3da47d852b5164cdb739755cb85630 | SIL OFL 1.1 | yes, in `fonts/` (the build uses the npm copy) |
| inter-latin-500-normal.woff2 | labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz | 7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865 | SIL OFL 1.1 | yes, in `fonts/` (the build uses the npm copy) |
| inter-latin-400-normal.woff2 | small notes | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz | 96065785398c97f83cf8069603d8cf8ff16e07d84e0cc25858a8f4187c3969a1 | SIL OFL 1.1 | yes, in `fonts/` (the build uses the npm copy) |
| kokoro-v1.0.onnx | narration voice (af_heart) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | Apache 2.0 (Kokoro-82M) | no, setup.sh fetches it |
| voices-v1.0.bin | narration voice | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | Apache 2.0 (Kokoro-82M) | no, setup.sh fetches it |
| chrome-headless-shell-linux64.zip | draws the frames | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802 | Chrome for Testing terms | no, setup.sh fetches it |
| sherpa-onnx-whisper-base.en.tar.bz2 | optional check that the narration is understood (asr.py) | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | 475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542 | MIT (Whisper) | no, setup.sh fetches it with WITH_CHECK=1 |
| three.js 0.188.0, playwright-core 1.66.1 | 3D drawing, driving the browser | npm registry, exact addresses in src/app/package-lock.json | in package-lock.json | MIT, Apache 2.0 | no, setup.sh fetches them |

Made by this project's own code, and included so the build can start at once:

| File | Made by | SHA-256 |
|---|---|---|
| data/narration.flac | tts.py | ad782adcf3bc48e77a849c03cfcaeb34495cd036ff15fa9e64581817d609f4bf |
| data/final-mix.flac | audio.py and the loudness step in build.sh | e6b3dc1b82cdbc948e16ae75b575242b7c893ccec8043a3a5a39e160a386f770 |
| data/film.srt | srt.py | 66dd36a9f3fc8dc1ea586e73d5a6d1ab6029c2ecb85f093b92c5755877109f09 |
| src/app/timeline.json | tts.py | d438c289e8eb6992e3361103ed581305e0e656165b9f3146c7d03be574904185 |
| src/app/timeline-first.json | first-cut/tts.py | a5ae1a8ca0ded1f4466ff076802a905eb8dd9073e9ebf92070ef61adb6279e31 |
| src/app/d/plate_off.png | phys.py | 8569a3be0591faff73eebe245f64ffbd02d0a93c241c8cca80329eae06fc4d85 |
| src/app/d/plate_cl.png | phys.py | 9609aeda17f86297e635d6ac430510795cb776fc25243c742d29c44bab7d9b8f |
| src/app/d/plate_q.png | phys.py | 84123a16049a72bdc5fec519b1dc2b0f4de06f4332024275c3a5b91687cacd8b |
| src/app/d/bmap.png | phys.py | a7fefb66088f94a83adb0c5dc344977af7a55c2c688e2534d4f5016902942a9c |
| src/app/d/lines.json | phys.py | 608ae852bf780afdcdc7c3860bbf8bf5657b16d420057fb2e441069f72816567 |
