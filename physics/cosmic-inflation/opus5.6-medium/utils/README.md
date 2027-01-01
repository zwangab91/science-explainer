# Rebuild "Cosmic Inflation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [cosmic-inflation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/cosmic-inflation/opus5.6-medium/cosmic-inflation-rebuild.tar.gz) (90 MB, SHA-256 `1fc63f843535db9f82645ee38f5cc3bf68bd62969e13c82f69ae482ffa6727c3`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## More downloads for this film

These are too large for the main package. Save each one under the name in the first column. BUILD.md says where to put them.

| Save as | Size | SHA-256 | Purpose |
|---|---|---|---|
| [hall-pictures.tar](https://storage.googleapis.com/science-explainer-films/physics/cosmic-inflation/opus5.6-medium/cosmic-inflation-hall-pictures.tar) | 237 MB | `fd65417a616d1684e1635f5ad050ba66b9e557478d6eb48346e7a331a3d1b791` | optional: finished Blender pictures of the tea hall, saves about 50 minutes |

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 3 kB | `499d11e3a5bf656e` |
| `src/pictures/hand.pic` | other | 3,647 kB | `8a8f824a0964b7c7` |
| `src/pictures/milk.pic` | other | 7,480 kB | `ffc495a8b2b73ce1` |
| `src/pictures/orange.pic` | other | 8,371 kB | `3d7f7cc5f0fd1a2e` |
| `src/pictures/pot.pic` | other | 9,809 kB | `dcb7d2d8746ed433` |
| `src/pictures/tel.pic` | other | 3,602 kB | `cd8354fd87214293` |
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
| `src/inputs/hand.glb` | 3D model | 94 kB | `291790c14f7f88a7` |
| `src/inputs/hyg.csv.gz` | other | 13,636 kB | `9e914eb4544c1d8f` |
| `src/inputs/cmb/nx.png` | picture | 773 kB | `6286cb983a877a58` |
| `src/inputs/cmb/ny.png` | picture | 773 kB | `8a88bb6e87ed0306` |
| `src/inputs/cmb/nz.png` | picture | 773 kB | `0fe56c258f65dcd9` |
| `src/inputs/cmb/px.png` | picture | 773 kB | `2e212fee9ac92586` |
| `src/inputs/cmb/py.png` | picture | 772 kB | `a69ccc70c7e04a7c` |
| `src/inputs/cmb/pz.png` | picture | 772 kB | `a13273a526810c44` |
| `audio/mix.flac` | other | 32,352 kB | `898d901654ff7148` |
| `audio/vo.flac` | other | 5,398 kB | `6a5d4137142d61a7` |
