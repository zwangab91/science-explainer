# Inputs

No stock footage, photographs or recorded music are used.

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Kontur Population 20231101 (`kontur_population_20231101.gpkg.gz`) | every light on the map (`sim/kontur.py`, `sim/kd.py`) | https://geodata-eu-central-1-kontur-public.s3.amazonaws.com/kontur_datasets/kontur_population_20231101.gpkg.gz | `c2bab6da398bb29559b1d6c1333537a6066d299f657329d39b93754717e3bc74` | CC BY 4.0 | no (2.4 GB), setup.sh fetches it |
| Buildings, Istanbul (`data/maps/building.parquet`) | close-ups | Overture Maps release 2026-12-16.0, extracted with `sim/osm.py` | `c7cceda0d308f875f3804a02d0c7319a9bb3e0ffa2b0e9721e481ac78f6266f0` | ODbL, © OpenStreetMap contributors, Overture Maps Foundation | yes |
| Water, Istanbul (`data/maps/water.parquet`) | close-ups | same | `b70e1f168df22a48145bbcde97262a5d188e46ba2e602148a00815116a56d533` | ODbL | yes |
| Buildings, Rome (`data/maps/rome_building.parquet`) | close-ups | same | `5f5e108bd66662d13156a649c9efc46526a3a95430fb71547ca3b42e62c9a08f` | ODbL | yes |
| Water, Rome (`data/maps/rome_water.parquet`) | close-ups | same | `f818e2aa0483fe28ad4388edfc6f3b693dc36e72ad07c632e022934cc39ee40a` | ODbL | yes |
| Natural Earth 1:10m land | coastlines (`sim/land.py`) | https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_10m_land.geojson | `1ac90796408bc6ad6911d69448485d3c4dbf2190370080368a09976e1c9f7416` | public domain | yes, gzipped |
| Natural Earth lakes | same | .../v5.1.2/geojson/ne_10m_lakes.geojson | `2d036f53dedec578001c5c30c2959ee7d4eebc1306900fa4367c49929ec8f2d9` | public domain | yes, gzipped |
| Natural Earth minor islands | same | .../v5.1.2/geojson/ne_10m_minor_islands.geojson | `8c933ca7a4760256bdc46408355706e39764b0fa01c160c28888b90b4faec29f` | public domain | yes, gzipped |
| Natural Earth land borders | same | .../v5.1.2/geojson/ne_10m_admin_0_boundary_lines_land.geojson | `74d9c16229c095fde65943a9919e337682f044bcebccb120764f38edf3b70f4a` | public domain | yes, gzipped |
| Relief picture `earth-topology.png` | shading of the land | inside npm `three-globe@2.45.7` | integrity hash in `src/web/package-lock.json` | MIT (package) | no, setup.sh fetches it |
| Microsoft Rocketbox avatars: Female_Adult 01, 04, 06, 07 and Male_Adult 02, 03, 05, 07, with neutral walk and idle animations | the people in the square (`src/web/a`, already converted) | https://github.com/microsoft/Microsoft-Rocketbox (commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9 is the current one) | of the converted files: `data/checksums.txt` | MIT | yes, converted |
| GPT-2, 124M (`gpt2-pytorch_model.bin`, `gpt2-vocab.json`, `gpt2-merges.txt`) | how surprising each letter is (`letters.py`, `sim/gpt2.py`) | https://s3.amazonaws.com/models.huggingface.co/bert/gpt2-pytorch_model.bin and the two others beside it | `7c5d3f4b8b76583b422fcb9189ad6c89d5d97a094541ce8932dce3ecabde1421`, `196139668be63f3b5d6574427317ae82f612a97c5d1cdaf36ed2256dbf636783`, `1ce1664773c50f3e0cc8842619a93edc4624525b728b188a9e0be33b7726adc5` | MIT | no; the result, `src/weblet/letters.json`, is. `GPT2=1 bash setup.sh` fetches it |
| Kokoro voice model and voices (voice `af_heart`) | narration (`tts.py`) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5`, `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, setup.sh fetches them; the recorded narration is included |
| Fraunces (`src/fonts/Fraunces.ttf`) | title and numbers | from npm `@fontsource/fraunces@6.0.3`, converted to TrueType | `c2ec24ac36d7b8e1a40265fbbf367539c0b3768bff1192e6d199533539691c57` | SIL OFL 1.1 | yes |
| Inter 500 and 600 | labels | from npm `@fontsource/inter@6.0.2`, converted to TrueType | `2142c375345938cec403cdb883d90894ea448691e320f02e70e9bc24cd97e864`, `3855d498f014480cec04e5c165978f6d6f701de3d20f0ae23e19ed500bb169b4` | SIL OFL 1.1 | yes |
| Chrome for Testing headless shell 159.0.8154.112 | draws the square and the letters | https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip | `698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802` | see the licence in the download | no, setup.sh fetches it |
| three 0.188.0, meshoptimizer 1.3.0, playwright-core 1.66.1 | drawing, simpler distant figures, running the browser | npm | in `src/web/package-lock.json` | MIT, MIT, Apache 2.0 | no, setup.sh fetches them |

## Made by this film's code and included

`data/vo.flac` (narration), `data/music.flac`, `data/mix.flac`, `data/final-mix.m4a` (the published film's own compressed sound), `data/timeline.json` (start of every sentence), `data/film.srt`, `data/face.png` (picture for the lamp wall), `data/kd.json` (the 23 cuts), `data/pope.json` (where the Vatican is in each frame), `src/weblet/letters.json`. Checksums are in `data/checksums.txt`.
