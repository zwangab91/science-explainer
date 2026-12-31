# Rebuild "Radioactive Half-Life"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [half-life-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/half-life/opus5.6-medium/half-life-rebuild.tar.gz) (81 MB, SHA-256 `ffde4d92d55e7b43c7aedf0fc1fe291ba1034ef99ded302a5ec4503459722746`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 3 kB | `685fb2d59ebbc1fe` |
| `src/bl/horse.png` | picture | 888 kB | `2bf9eb729563ed5e` |
| `src/fonts/cormorant-garamond-latin-400-italic.ttf` | font | 89 kB | `7ee0a9b067f813dc` |
| `src/fonts/cormorant-garamond-latin-400-normal.ttf` | font | 86 kB | `25783352675a4126` |
| `src/fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `src/fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `src/fonts/cormorant-garamond-latin-600-italic.ttf` | font | 89 kB | `5c750663bb0fa453` |
| `src/fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `src/fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `src/fonts/inter-ext.ttf` | font | 82 kB | `73cae11a08cd8ff5` |
| `src/fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `src/fonts/inter-greek-500-normal.ttf` | font | 15 kB | `6be5d3f8a274b7d2` |
| `src/fonts/inter-greek-600-normal.ttf` | font | 15 kB | `f10f166d5f9cf7e4` |
| `src/fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `src/fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `src/fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
| `audio/final-mix.flac` | other | 16,657 kB | `b427113aaea771f6` |
| `audio/final-mix.m4a` | other | 7,492 kB | `076a51b4bb1fc3fc` |
| `audio/narration.flac` | other | 5,455 kB | `88e5ecd246637b0d` |
| `data/plates/cave_c_amb.xz` | other | 4,863 kB | `3287dbe07b0a9301` |
| `data/plates/cave_c_t1.xz` | other | 6,305 kB | `23db2e4e83b5bec0` |
| `data/plates/cave_w_amb.xz` | other | 7,511 kB | `e0f64d5b43ba046f` |
| `data/plates/cave_w_t1.xz` | other | 8,672 kB | `4c7ab22e5ed4a30d` |
| `data/plates/cave_w_t2.xz` | other | 8,622 kB | `5fc64388cccff1f9` |
| `data/plates/tree.json` | large data file | 276 kB | `1a79d215f3154d91` |
| `data/plates/tree_bare.xz` | other | 3,758 kB | `7222753a3be3ff64` |
| `data/plates/tree_live.xz` | other | 4,642 kB | `8f90fe3768311bd1` |
| `data/plates/uran.xz` | other | 5,500 kB | `dc28ccf408cdce41` |
