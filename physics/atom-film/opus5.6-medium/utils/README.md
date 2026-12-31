# Rebuild "What If You Were an Atom?"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [atom-film-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/atom-film/opus5.6-medium/atom-film-rebuild.tar.gz) (41 MB, SHA-256 `44780c5791aa0d67e5f04c0b67ac1a291412dd525ac2d943f9b6c9fc4f3fff6d`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `63872ffd15cf38c7` |
| `audio/final-mix.flac` | other | 17,308 kB | `24ca7ebbdb88e08f` |
| `audio/narration-first.flac` | other | 5,334 kB | `7a83c06f8daf50cb` |
| `audio/narration.flac` | other | 5,354 kB | `50d6bd390c755cc1` |
| `data/md.bin` | binary data | 14,008 kB | `15f9f306c2fd7e57` |
| `data/o2.ass` | other | 63 kB | `19aa95a98004a982` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
