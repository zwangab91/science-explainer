# Inputs
Included in this archive:
- fonts/: Cormorant Garamond and Inter (SIL Open Font License), from the npm packages @fontsource/cormorant-garamond and @fontsource/inter, converted to TTF. dejavu.ttf: DejaVu Sans (free Bitstream Vera licence), dejavu-fonts.github.io. Inter-ext and the Greek files are Inter subsets.
- a/avatar.fbx: Microsoft Rocketbox avatar Female_Adult_01 (MIT licence), https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/Assets/Avatars/Adults/Female_Adult_01/Export/Female_Adult_01.fbx
- a/pack.npy, a/noise.npy, a/body.npz: made by prep.py (fixed seed 3).
- audio/vo.flac: the recorded narration. audio/mix.flac: the final sound mix.
- el.py: shares of each element's origin, typed from the papers named in sources-and-accuracy.md.
Not included (large, public), needed only to record the narration again:
- models/kokoro-v1.0.onnx and models/voices-v1.0.bin (Apache 2.0): https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
- models/sherpa-onnx-whisper-base.en (MIT), only for the speech check in asr.py: https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models

Checksums (SHA-256): inputs.sha256 for the included files, models.sha256 for the voice model.
