# Rebuild "Least Action"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [least-action-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/least-action/opus5.6-medium/least-action-rebuild.tar.gz) (80 MB, SHA-256 `9cd25792e326a102f9ebd25492d5844b0cf0febbb56cb52a5d8713d191c36d62`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 1 kB | `9fd54a47b91dc8db` |
| `audio/final-mix.flac` | other | 21,797 kB | `c5ef5bd2872bd5d0` |
| `audio/final-mix.m4a` | other | 7,802 kB | `3b78c0551f8d8ec4` |
| `audio/narration.flac` | other | 5,309 kB | `96b05ea2b8bbda94` |
| `plates/fish.exr` | rendered picture data | 1,690 kB | `793cef4bc7ab825c` |
| `plates/mirror.exr` | rendered picture data | 2,719 kB | `1246e65bb0416b40` |
| `plates/pond.exr` | rendered picture data | 40,213 kB | `11d6a3be93eb62c6` |
| `fonts/InterDisplay-Light.otf` | other | 602 kB | `15ffcace125a2efd` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
