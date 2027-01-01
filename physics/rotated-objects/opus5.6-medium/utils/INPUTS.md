# Inputs

| file | used for | address | SHA-256 | licence | included |
|---|---|---|---|---|---|
| img/cube.png, img/frame.png, img/sphere.png | real pictures at 3:45 to 4:00 | figures 3 and 5, and 4, of https://arxiv.org/pdf/2409.04296v1 , extracted with `pdfimages -png`; the same figures are in https://doi.org/10.1038/s42005-025-02003-6 | see inputs.sha256 | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ ; full credit below; only frame.png is cropped | yes |
| fonts/inter-*.ttf | labels | npm @fontsource/inter | see inputs.sha256 | OFL 1.1 | yes |
| fonts/cormorant-*.ttf | title | npm @fontsource/cormorant-garamond | see inputs.sha256 | OFL 1.1 | yes |
| models/kokoro-v1.0.onnx, voices-v1.0.bin | narration (only for REMAKE=1) | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh fetches them |

Everything else in the picture is calculated by the code. Music and effects are synthesized in src/audio.py.

Picture credit: D. Hornof, V. Helm, E. de Dios Rodriguez, T. Juffmann, P. Haslinger and P. Schattschneider, "A snapshot of relativistic motion: visualizing the Terrell-Penrose effect", Communications Physics 8, 161 (2025), https://doi.org/10.1038/s42005-025-02003-6, licensed under CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. The photo of the cube is cropped.
