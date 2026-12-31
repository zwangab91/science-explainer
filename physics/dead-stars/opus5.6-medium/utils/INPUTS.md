# Input files

All are in this archive except the speech models, which are only needed to re-record the voice (the recording is included).

| File | What | From | Licence |
|---|---|---|---|
| earth-blue-marble.jpg | Earth's surface | npm package three-globe 2.45.7, example/img (NASA Blue Marble) | Public domain image; package MIT |
| assets/clouds_alpha.png | Earth's clouds | three-globe 2.45.7, example/clouds/clouds.png, resized to 4096 x 2048 with Pillow (filter 3), transparency channel only | package MIT |
| assets/hyg.csv | Star positions and brightness, HYG 4.1 | https://raw.githubusercontent.com/astronexus/HYG-Database/main/hyg/CURRENT/hygdata_v41.csv | CC BY-SA 4.0 |
| assets/stars.npy, assets/mw.npy | Star list; drawn Milky Way glow | made by sky.py | this film |
| assets/nycf.png | New York from space, 11 October 2024, gap filled with 18 October 2024 | made by nyc2.py then nyc3.py from https://sentinel-cogs.s3.us-west-2.amazonaws.com/ , tiles 18T WL, WK, XL, XK | Contains modified Copernicus Sentinel data 2024, free and open |
| assets/wd.npy, assets/ns.npy | Calculated white dwarfs and neutron stars | made by phys.py | this film |
| model.npz | Colour table (only the star-colour part is used here) | our film "What If You Fell Into the Sun?" | this series |
| fonts/cormorant-garamond-*.ttf | Cormorant Garamond | npm @fontsource/cormorant-garamond, converted to TTF | SIL OFL 1.1 |
| fonts/inter-*.ttf | Inter | npm @fontsource/inter, converted to TTF | SIL OFL 1.1 |
| fonts/dejavu.ttf | DejaVu Sans | DejaVu fonts | DejaVu licence (free) |
| audio/vo2.flac | Recorded narration | Kokoro voice af_heart, made by vo.py then splice.py | this film |
| audio/final.flac | Final sound mix | made by audio.py then master.sh | this film |
| models/kokoro-v1.0.onnx, models/voices-v1.0.bin (not included) | Speech model | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 ; SHA-256 7d5df8ec…36a6c5 and bca610b8…1fbf7d | Apache 2.0 |
| models/sherpa-onnx-whisper-base.en (not included) | Speech check only | https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models | MIT |
