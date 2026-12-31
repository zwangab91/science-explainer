# Rebuild "The Relativity of Simultaneity"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [simultaneity-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/simultaneity/opus5.6-medium/simultaneity-rebuild.tar.gz) (61 MB, SHA-256 `c3524f44aecad0e34d2108c2379f6446d909cfdbe8c96491127fdce6de09751a`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 3 kB | `676bcea52e34fe24` |
| `src/rocketbox.sha256` | other | 3 kB | `cdcab8a4832df4a0` |
| `src/web/fonts/fraunces-latin-500-normal.woff2` | font | 18 kB | `66bd9320d789886c` |
| `src/web/fonts/inter-latin-500-normal.woff2` | font | 24 kB | `7cf76116ec98713c` |
| `src/web/fonts/inter-latin-600-normal.woff2` | font | 24 kB | `0b0d840f821fa16a` |
| `src/web/a/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/web/a/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `src/web/a/f_idle.fbx` | 3D model | 2,959 kB | `fd68b33ea9e290dc` |
| `src/web/a/f_walk.fbx` | 3D model | 1,003 kB | `e210c9e34949a4ea` |
| `src/web/a/leo.fbx` | 3D model | 495 kB | `c1f5f218684baae3` |
| `src/web/a/leo_body_color.jpg` | picture | 275 kB | `ce6cd4cbc9e3ee96` |
| `src/web/a/leo_body_normal.jpg` | picture | 262 kB | `b157e21f7a9d15cc` |
| `src/web/a/leo_head_color.jpg` | picture | 184 kB | `a212e735922701fe` |
| `src/web/a/leo_head_normal.jpg` | picture | 245 kB | `0a9e819f730753e9` |
| `src/web/a/m_idle.fbx` | 3D model | 2,419 kB | `818cc185af213905` |
| `src/web/a/m_sit.fbx` | 3D model | 5,869 kB | `c5aeab85a7daa507` |
| `src/web/a/maya.fbx` | 3D model | 609 kB | `8cbaf86576004b96` |
| `src/web/a/maya_body_color.jpg` | picture | 222 kB | `d82371f9dfe1baed` |
| `src/web/a/maya_body_normal.jpg` | picture | 207 kB | `e71ee2d09d3eb859` |
| `src/web/a/maya_head_color.jpg` | picture | 210 kB | `b65f0e96ce038f09` |
| `src/web/a/maya_head_normal.jpg` | picture | 179 kB | `a64d734851f0a02d` |
| `src/web/a/maya_opacity_color.png` | picture | 799 kB | `15661c42ecce4c88` |
| `src/web/a/sit.fbx` | 3D model | 509 kB | `e0d979315a5f1105` |
| `src/web/a/sit_body_color.jpg` | picture | 163 kB | `0aced67ff84e4f7f` |
| `src/web/a/sit_body_normal.jpg` | picture | 183 kB | `4b7cb447cc18172e` |
| `src/web/a/sit_head_color.jpg` | picture | 183 kB | `149591e912def49f` |
| `src/web/a/sit_head_normal.jpg` | picture | 151 kB | `c8a89bbe87fd88a2` |
| `src/web/a/sit_opacity_color.png` | picture | 1,115 kB | `00138defb34c1af7` |
| `src/web/a/walk.fbx` | 3D model | 592 kB | `faaa677ad270784b` |
| `src/web/a/walk_body_color.jpg` | picture | 197 kB | `7fa2f371959d1621` |
| `src/web/a/walk_body_normal.jpg` | picture | 258 kB | `d5d0f91828ef69b9` |
| `src/web/a/walk_head_color.jpg` | picture | 194 kB | `6a72b7f355f2568c` |
| `src/web/a/walk_head_normal.jpg` | picture | 162 kB | `44de1c9ae36d3589` |
| `src/web/a/walk_opacity_color.png` | picture | 989 kB | `bf1b3c665e43b200` |
| `audio/film-sound.m4a` | other | 7,345 kB | `7cba2a82e549c88c` |
| `audio/final-mix.flac` | other | 36,453 kB | `9fa0076529431742` |
| `audio/narration.flac` | other | 5,063 kB | `2069e48950422c91` |
