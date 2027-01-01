# Rebuild "Maxwell's Demon"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [maxwells-demon-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/maxwells-demon/opus5.6-medium/maxwells-demon-rebuild.tar.gz) (37 MB, SHA-256 `b9c39e722e954c4b76ac74ee02ebc8cf8bee7c12edd644ba0337409d56de6be3`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `data/head.bin` | binary data | 1,043 kB | `260c39913a949e5f` |
| `data/horn.bin` | binary data | 442 kB | `74988fc8b809c452` |
| `data/mix.flac` | other | 16,246 kB | `46c9f4e0b840781b` |
| `data/torso.bin` | binary data | 882 kB | `9280cbe566de1e99` |
| `data/vo.flac` | other | 6,209 kB | `a59c2f59cc37da71` |
| `data/sim/flap.bin` | binary data | 2,615 kB | `ac0f1edcefd15ab9` |
| `data/sim/hook.bin` | binary data | 2,615 kB | `3bf9bd3d68fd429a` |
| `data/sim/open.bin` | binary data | 4,647 kB | `550ec9e7c63af6ad` |
| `data/sim/open2.bin` | binary data | 4,647 kB | `5d0d6402b5714ded` |
| `data/sim/sort.bin` | binary data | 4,067 kB | `a187b0f3717c5935` |
