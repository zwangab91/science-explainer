# Rebuild "What If I Kept Shrinking?"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [shrinking-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/shrinking/opus5.6-medium/shrinking-rebuild.tar.gz) (76 MB, SHA-256 `1c474a01c5cb4e4a7619650626cdd98b33f79c33c039cb8ea163a486757d6158`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## More downloads for this film

These are too large for the main package. Save each one under the name in the first column. BUILD.md says where to put them.

| Save as | Size | SHA-256 | Purpose |
|---|---|---|---|
| [plates-close-up.tar](https://storage.googleapis.com/science-explainer-films/physics/shrinking/opus5.6-medium/shrinking-plates-close-up.tar) | 76 MB | `625ebbc2d1396dcfc8199b8d85ba858578f3a65f308b91ab8ee62d54fc44b622` | optional: six more finished Blender skin pictures, unpack over the first archive; without it setup.sh installs Blender and build.sh makes them again |

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `7fc3449419313768` |
| `plates-close-up.sha256` | other | 1 kB | `f37c93262eb39287` |
| `src/hand.glb` | 3D model | 94 kB | `291790c14f7f88a7` |
| `src/pdb/20240101-pdb1kx5.gz` | other | 349 kB | `b0de1ad47e50e4cb` |
| `src/fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `src/fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `src/fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `src/fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `src/fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `src/fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
| `audio/film-sound.m4a` | other | 8,148 kB | `e8dcdc0f98812fc3` |
| `audio/final-mix.flac` | other | 30,311 kB | `7a943548d376464d` |
| `audio/narration.flac` | other | 5,289 kB | `a6dde92820816a1f` |
| `plates/plate00.mkv` | other | 1,354 kB | `6eafb5704632e381` |
| `plates/plate01.mkv` | other | 1,896 kB | `97f25d6ffe7e0031` |
| `plates/plate02.mkv` | other | 2,578 kB | `851cbaffb7a9f8a3` |
| `plates/plate03.mkv` | other | 2,977 kB | `db4e84fc81b03960` |
| `plates/plate04.mkv` | other | 4,111 kB | `0524a3c0cad38b70` |
| `plates/plate05.mkv` | other | 4,116 kB | `0658be86baa23fa8` |
| `plates/plate06.mkv` | other | 6,341 kB | `6cc1dd6e3fe8da7e` |
| `plates/plate07.mkv` | other | 8,379 kB | `9721b00a647e97a6` |
