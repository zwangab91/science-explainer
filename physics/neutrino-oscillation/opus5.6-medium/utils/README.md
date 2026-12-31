# Rebuild "Neutrino Oscillation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [neutrino-oscillation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/neutrino-oscillation/opus5.6-medium/neutrino-oscillation-rebuild.tar.gz) (39 MB, SHA-256 `09eacf3bbacf35b426051d9beae83e9ebf971f54a6e1e14d0e7f0d542b161cd3`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `85e3551bc18c8ac9` |
| `src/app/tex/clouds.png` | picture | 5,033 kB | `35c46d8b29651a99` |
| `src/app/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/app/tex/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `src/app/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `src/app/tex/japan.bin` | binary data | 2,951 kB | `ef875d395b6c4f3c` |
| `src/app/tex/jp_far.bin` | binary data | 1,972 kB | `2ad0b63a1a0b05cd` |
| `src/app/tex/jp_near.bin` | binary data | 4,469 kB | `e768ff70ce087107` |
| `src/app/tex/wood.jpg` | picture | 414 kB | `3986fe3bd7d3c24b` |
| `src/app/a/leo.fbx` | 3D model | 495 kB | `c1f5f218684baae3` |
| `src/app/a/leo_body_color.jpg` | picture | 274 kB | `6138ce077fcfb984` |
| `src/app/a/leo_body_normal.jpg` | picture | 262 kB | `b157e21f7a9d15cc` |
| `src/app/a/leo_body_specular.jpg` | picture | 75 kB | `fdeb20c0e060dede` |
| `src/app/a/leo_head_color.jpg` | picture | 184 kB | `a212e735922701fe` |
| `src/app/a/leo_head_normal.jpg` | picture | 245 kB | `0a9e819f730753e9` |
| `src/app/a/leo_head_specular.jpg` | picture | 122 kB | `a45e52c2ddb27964` |
| `src/app/a/m_idle.fbx` | 3D model | 2,419 kB | `818cc185af213905` |
| `src/inputs/leo_body_color.orig.jpg` | picture | 275 kB | `ce6cd4cbc9e3ee96` |
| `audio/final-mix.m4a` | other | 7,068 kB | `bec8bda49b6b8b73` |
| `audio/mix.flac` | other | 14,041 kB | `38c67efad170e2f2` |
| `audio/narration.flac` | other | 5,256 kB | `45c8b83827796570` |
