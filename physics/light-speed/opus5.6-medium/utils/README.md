# Rebuild "Moving at the Speed of Light"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [light-speed-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/light-speed/opus5.6-medium/light-speed-rebuild.tar.gz) (47 MB, SHA-256 `7fddd995e876f2e149cdc8531ff6347493b0e50ed43d49ed113fce7636912766`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 4 kB | `fdacf6ebb036812b` |
| `audio/final-mix.flac` | other | 16,163 kB | `ee2bbfde4840b6a3` |
| `audio/narration.flac` | other | 5,952 kB | `9c185cfbdd3e04f5` |
| `data/blender/astro_run00.png` | picture | 272 kB | `293e9644a8221f2d` |
| `data/blender/astro_run01.png` | picture | 273 kB | `6b351bd26434add3` |
| `data/blender/astro_run02.png` | picture | 291 kB | `8291ccfde50c3569` |
| `data/blender/astro_run03.png` | picture | 290 kB | `5c3f56a95c58f668` |
| `data/blender/astro_run04.png` | picture | 287 kB | `833915ef3ab74b76` |
| `data/blender/astro_run05.png` | picture | 283 kB | `eeffd003b8046169` |
| `data/blender/astro_run06.png` | picture | 282 kB | `0dcb1a87049dbb57` |
| `data/blender/astro_run07.png` | picture | 280 kB | `e0159586335baefa` |
| `data/blender/astro_run08.png` | picture | 282 kB | `fb1279aaa620dcd6` |
| `data/blender/astro_run09.png` | picture | 285 kB | `19bc27f5497823ae` |
| `data/blender/astro_run10.png` | picture | 286 kB | `6a5d1bf054c6a7fc` |
| `data/blender/astro_run11.png` | picture | 282 kB | `cf2d9e00cac08be4` |
| `data/blender/astro_run12.png` | picture | 273 kB | `daf44c027fc5e124` |
| `data/blender/astro_run13.png` | picture | 274 kB | `aa6ab22e256ad453` |
| `data/blender/astro_run14.png` | picture | 290 kB | `21f3f5acbe308da8` |
| `data/blender/astro_run15.png` | picture | 289 kB | `0f437d508b16d289` |
| `data/blender/astro_run16.png` | picture | 285 kB | `dd065e94755e7958` |
| `data/blender/astro_run17.png` | picture | 281 kB | `aebf678374ed6bc6` |
| `data/blender/astro_run18.png` | picture | 278 kB | `777d44f1195c87f4` |
| `data/blender/astro_run19.png` | picture | 278 kB | `945c42a7c0922cc2` |
| `data/blender/astro_run20.png` | picture | 280 kB | `83408809789605c9` |
| `data/blender/astro_run21.png` | picture | 285 kB | `391e220cbac952b5` |
| `data/blender/astro_run22.png` | picture | 286 kB | `bf5959ca5ee248e4` |
| `data/blender/astro_run23.png` | picture | 283 kB | `9b264e0d3d38b2a0` |
| `data/blender/astro_stand.png` | picture | 253 kB | `873dcf8974311d38` |
| `data/blender/astro_tr00.png` | picture | 256 kB | `51ca971c7bd71dd4` |
| `data/blender/astro_tr01.png` | picture | 257 kB | `a37afb2d344f1328` |
| `data/blender/astro_tr02.png` | picture | 264 kB | `d46c6400b67ff668` |
| `data/blender/astro_tr03.png` | picture | 275 kB | `2d299081124ee69b` |
| `data/blender/astro_tr04.png` | picture | 284 kB | `d83969c4dd09ca01` |
| `data/blender/astro_tr05.png` | picture | 287 kB | `3b0b2208678075d0` |
| `data/blender/astro_tr06.png` | picture | 290 kB | `55987206f610c9ee` |
| `data/blender/astro_tr07.png` | picture | 287 kB | `3b00afcc33909582` |
| `data/blender/astro_tr08.png` | picture | 285 kB | `104e6d1f7008e36f` |
| `data/blender/astro_tr09.png` | picture | 285 kB | `fbc559dd63741b20` |
| `data/blender/astro_tr10.png` | picture | 286 kB | `0d68591530327324` |
| `data/blender/astro_tr11.png` | picture | 282 kB | `4274ffb181fd36f4` |
| `data/blender/cp_hard.exr` | rendered picture data | 4,510 kB | `6597bd23833ca508` |
| `data/blender/cp_in.exr` | rendered picture data | 4,347 kB | `139823f6ac2ef4d2` |
| `data/blender/cp_soft.exr` | rendered picture data | 4,736 kB | `53040fd23fa4e4d5` |
| `data/blender/ship.png` | picture | 447 kB | `3881267a71fdae7f` |
| `fonts/InterDisplay-Light.otf` | other | 602 kB | `15ffcace125a2efd` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Thin.otf` | other | 570 kB | `635ca2fcfbc6d9e8` |
