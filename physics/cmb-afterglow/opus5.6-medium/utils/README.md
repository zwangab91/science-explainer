# Rebuild "The Big Bang's Afterglow"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [cmb-afterglow-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/cmb-afterglow/opus5.6-medium/cmb-afterglow-rebuild.tar.gz) (32 MB, SHA-256 `2b5b28ff37e0cb65112e116a2202f3eaac220999731ca082820d2c29b4278c0f`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `407f6d963c8539ec` |
| `src/web0/tex/pig0.i` | other | 842 kB | `7cad71a99060da38` |
| `src/web0/tex/pig0.v` | other | 1,263 kB | `c028d74d85145c18` |
| `src/web0/tex/pig1.i` | other | 566 kB | `6fd00bc51cd5f3d0` |
| `src/web0/tex/pig1.v` | other | 849 kB | `63c332a6df46e401` |
| `audio/final-mix.flac` | other | 22,395 kB | `769377ff30537c30` |
| `audio/narration.flac` | other | 5,756 kB | `e84fc139da76189b` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
