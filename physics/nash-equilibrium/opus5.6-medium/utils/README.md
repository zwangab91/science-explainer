# Rebuild "Nash Equilibrium"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [nash-equilibrium-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/nash-equilibrium/opus5.6-medium/nash-equilibrium-rebuild.tar.gz) (25 MB, SHA-256 `f5046777ebce65ee5e79189a155961068124ec011f7110ece730d8aa2eb612dd`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 0 kB | `41a2ab585e2a0f47` |
| `audio/final-mix.flac` | other | 18,946 kB | `d204a56904bc024f` |
| `audio/narration.flac` | other | 5,769 kB | `3056e58e18bf3731` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
