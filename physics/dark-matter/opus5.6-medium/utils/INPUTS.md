# Inputs

Everything the film needs that this archive's code does not create. All files are included except the voice and speech models (over 700 MB, fixed public releases).

| File | From | Licence |
|---|---|---|
| ngc3198.csv | Rotation curve of NGC 3198 from the SPARC database, https://astroweb.case.edu/SPARC/ (Lelli, McGaugh & Schombert 2016). Copied from https://github.com/Cisneros-Galaxy/RCFM, imported-data/galaxy/NGC3198_rotmod.csv | Public research data, cite the paper |
| tg/package/example/img/earth-blue-marble.jpg | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz. The picture is NASA's Blue Marble | Package MIT, picture public domain |
| fonts/inter-*.ttf | Inter, https://www.npmjs.com/package/@fontsource/inter | SIL Open Font License 1.1 |
| fonts/cormorant-garamond-*.ttf | Cormorant Garamond, https://www.npmjs.com/package/@fontsource/cormorant-garamond | SIL Open Font License 1.1 |
| fonts/dejavu.ttf | DejaVu Sans, https://dejavu-fonts.github.io | Bitstream Vera / DejaVu licence |
| kok/kokoro-v1.0.onnx, kok/voices-v1.0.bin (not included) | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | Apache 2.0 |
| kok/sherpa-onnx-whisper-base.en (not included, only for the listening check) | https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models | MIT |

Included results, so that no step has to be repeated: `audio/vo.wav` (narration), `audio/mix.wav` (final sound), `plates/*.png` (Blender pictures). The simulation results are in `simulation-data.tar.gz` beside this archive.
