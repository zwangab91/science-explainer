# Rebuild "The Casimir Effect"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [casimir-effect-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/casimir-effect/opus5.6-medium/casimir-effect-rebuild.tar.gz) (27 MB, SHA-256 `5b6c7168dbc53f228fda66f8a6fee0377dbb7762b13fb1d9bf1dd183b613f29d`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `33972b0110d141dd` |
| `audio/final-mix.flac` | other | 20,462 kB | `967eed9c70facec0` |
| `audio/narration.flac` | other | 6,227 kB | `ae2a5620a37e5df8` |
| `fonts/web/instrument-serif-latin-400-italic.woff2` | font | 22 kB | `1390fab08978bbb8` |
| `fonts/web/instrument-serif-latin-400-normal.woff2` | font | 20 kB | `5a55045f93edca72` |
| `fonts/web/inter-latin-400-normal.woff2` | font | 23 kB | `96065785398c97f8` |
| `fonts/web/inter-latin-ext-400-normal.woff2` | font | 32 kB | `8f7f48f992e5a00e` |
| `fonts/system/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
