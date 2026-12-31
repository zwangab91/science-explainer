# Rebuild "Renormalization"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [renormalization-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-rebuild.tar.gz) (42 MB, SHA-256 `0de4fdb3d8168957fc79e5acab277113430b2ccf657253314bb9b098233e7e08`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## More downloads for this film

These are too large for the main package. Save each one under the name in the first column. BUILD.md says where to put them.

| Save as | Size | SHA-256 | Purpose |
|---|---|---|---|
| [render-data.tar.gz.00](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.00) | 95 MB | `b8bb0b0a239c098cec0dd4fdd189cd8b01a1905f47a082850e034b14b07f5db3` | recorded simulation results, unpacked by unpack.sh |
| [render-data.tar.gz.01](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.01) | 95 MB | `03a6864808f75620f1121054a0b683cddb65474014f9d8e5c427bada51e7cf32` | recorded simulation results, unpacked by unpack.sh |
| [render-data.tar.gz.02](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.02) | 95 MB | `2296cc8dbe8c395754bd1469aa7f1344ae3d0bc6e69182d97d2573cea02f5b8e` | recorded simulation results, unpacked by unpack.sh |
| [render-data.tar.gz.03](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.03) | 95 MB | `c6af857824d398f98dd4df4ed34177e55d923d56e70dccf4d44b959f3929d897` | recorded simulation results, unpacked by unpack.sh |
| [render-data.tar.gz.04](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.04) | 95 MB | `3f7ba54a27cf0155a133255482635e09a21735adb8aeffe3255f56e20d057244` | recorded simulation results, unpacked by unpack.sh |
| [render-data.tar.gz.05](https://storage.googleapis.com/science-explainer-films/physics/renormalization/opus5.6-medium/renormalization-render-data.tar.gz.05) | 30 MB | `89004a939b054519eabc652959eec952f29adc70f9466a05b9513ac0932f172e` | recorded simulation results, unpacked by unpack.sh |

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `audio/mix.flac` | other | 35,790 kB | `e680a34a8cc60b46` |
| `audio/vo.flac` | other | 5,499 kB | `832256a4b27c5238` |
| `fonts/cormorant-garamond-latin-400-italic.ttf` | font | 89 kB | `7ee0a9b067f813dc` |
| `fonts/cormorant-garamond-latin-400-normal.ttf` | font | 86 kB | `25783352675a4126` |
| `fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `fonts/cormorant-garamond-latin-600-italic.ttf` | font | 89 kB | `5c750663bb0fa453` |
| `fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `fonts/inter-ext.ttf` | font | 82 kB | `73cae11a08cd8ff5` |
| `fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `fonts/inter-greek-500-normal.ttf` | font | 15 kB | `6be5d3f8a274b7d2` |
| `fonts/inter-greek-600-normal.ttf` | font | 15 kB | `f10f166d5f9cf7e4` |
| `fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
