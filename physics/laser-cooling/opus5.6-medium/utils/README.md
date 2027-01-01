# Rebuild "Laser Cooling"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [laser-cooling-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/laser-cooling/opus5.6-medium/laser-cooling-rebuild.tar.gz) (47 MB, SHA-256 `ca17214e0ff6b6781ee93284678d756467725805b1f21bf8a9d8e94e9a42d00f`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `models.sha256` | other | 0 kB | `9a92123435d00e21` |
| `src/audio/mix.flac` | other | 39,586 kB | `cb44d9d2462ed23a` |
| `src/audio/vo.flac` | other | 6,479 kB | `d40a59ab5fb34e71` |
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
