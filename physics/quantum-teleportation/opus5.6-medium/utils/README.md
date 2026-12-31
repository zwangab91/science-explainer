# Rebuild "Quantum Teleportation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [quantum-teleportation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/quantum-teleportation/opus5.6-medium/quantum-teleportation-rebuild.tar.gz) (63 MB, SHA-256 `0845381b3ee9b25f2450d9b7d1d2f321597a29a2fd4d9be36f95aa2c30977cc4`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 4 kB | `5afa08ee7719f122` |
| `src/web/tex/ny.jpg` | picture | 1,199 kB | `0f35c25b1fc8367d` |
| `src/web/tex/wood.jpg` | picture | 414 kB | `3986fe3bd7d3c24b` |
| `src/web/a/alice.fbx` | 3D model | 612 kB | `a578ec65cabf169d` |
| `src/web/a/alice_body_color.jpg` | picture | 228 kB | `809bfdf725148f67` |
| `src/web/a/alice_body_normal.jpg` | picture | 240 kB | `bfa8cbae453b9944` |
| `src/web/a/alice_head_color.jpg` | picture | 189 kB | `172c85ee8565b81b` |
| `src/web/a/alice_head_normal.jpg` | picture | 143 kB | `a20360b3c313d7da` |
| `src/web/a/alice_opacity_color.png` | picture | 967 kB | `90608c65a43f8ad9` |
| `src/web/a/bob.fbx` | 3D model | 540 kB | `1c65e292e9057a23` |
| `src/web/a/bob_body_color.jpg` | picture | 189 kB | `5977e35f3d88d6c3` |
| `src/web/a/bob_body_normal.jpg` | picture | 184 kB | `a80d3f585f2efa70` |
| `src/web/a/bob_head_color.jpg` | picture | 168 kB | `860c2bcae49d2bfa` |
| `src/web/a/bob_head_normal.jpg` | picture | 161 kB | `e8c76d33f1b1077e` |
| `src/web/a/bob_opacity_color.png` | picture | 884 kB | `6d25e1a0e08b1d63` |
| `src/web/a/f_idle.fbx` | 3D model | 2,335 kB | `0e7720884f3f4716` |
| `src/web/a/f_phone.fbx` | 3D model | 6,801 kB | `2e26fa50c9298a79` |
| `src/web/a/f_think.fbx` | 3D model | 2,136 kB | `089e041b5fbe673c` |
| `src/web/a/m_idle.fbx` | 3D model | 2,939 kB | `d6d13b12e1f8d677` |
| `src/web/a/m_phone.fbx` | 3D model | 6,124 kB | `c2d650e5c963c6b9` |
| `audio/final-mix.flac` | other | 38,903 kB | `e86da2e8e46eeebe` |
| `audio/final-mix.m4a` | other | 7,994 kB | `a126fd2f76da7c3a` |
| `audio/narration.flac` | other | 5,592 kB | `253df64ba769493f` |
| `fonts/LiberationSerif-Regular.ttf` | font | 394 kB | `705903ae1382f015` |
