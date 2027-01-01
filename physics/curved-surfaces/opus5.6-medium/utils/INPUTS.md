# Inputs

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| assets/earth-blue-marble.jpg | globe, maps, Earth | npm package three-globe 2.45.7, `example/img/earth-blue-marble.jpg` (NASA Blue Marble) | see inputs.sha256 | NASA imagery, public domain; package MIT | yes |
| assets/countries50m.geojson | outlines and areas of Greenland and Africa | https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson (fetched 2026-12-31) | see inputs.sha256 | Natural Earth, public domain | yes |
| src/fonts/inter-*.ttf | labels | npm @fontsource/inter, converted to TTF | see inputs.sha256 | SIL OFL 1.1 | yes |
| src/fonts/cormorant-*.ttf | title, captions in serif | npm @fontsource/cormorant-garamond, converted to TTF | see inputs.sha256 | SIL OFL 1.1 | yes |
| src/fonts/dejavu.ttf | spare | DejaVu Sans 2.37 | see inputs.sha256 | Bitstream Vera and Arev | yes |
| kokoro-v1.0.onnx, voices-v1.0.bin | narration voice af_heart | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | in setup.sh | Apache 2.0 | no, setup.sh fetches them |
| audio/narration.flac, audio/mix.flac, audio/final-mix.m4a | recorded voice; finished mix before the volume step; the published film's own compressed sound | made by src/vo.py, src/audio.py, src/finish.sh | see inputs.sha256 | made for this film | yes |
| data/A.npz, data/B.npz | motion of the pizza slice | made by src/gsim.py | see inputs.sha256 | made for this film | yes |

Pizza, wood, paper, orange, crisp, grass, roof, ant and Sun are all made by the code. No footage, photograph (other than the NASA Earth image) or recorded music was used.
