# Rebuild "Why Is There Something?"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [why-there-is-something-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/why-there-is-something/opus5.6-medium/why-there-is-something-rebuild.tar.gz) (178 MB, SHA-256 `df0cf0dca5d1ebae4a4b7e5ea5085f1c9b0ad04fbe9c5d1ba81e755e8a507529`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 2 kB | `2f7a52990947b329` |
| `src/clips/earth.mp4` | other | 7,648 kB | `c97d49600562a1d5` |
| `src/clips/tank.mp4` | other | 26,584 kB | `25b35159af2e568d` |
| `src/plates/balance.mkv` | other | 22,509 kB | `3ac209fc3bbeec33` |
| `src/plates/boxes-base.mkv` | other | 33,236 kB | `abdb6b37356a75fa` |
| `src/plates/boxes-flash.mkv` | other | 20,900 kB | `e8011c7f43744927` |
| `src/plates/grains.mkv` | other | 4,926 kB | `6223539bfd02f986` |
| `src/plates/large.mkv` | other | 11,751 kB | `17a0dcf9c2c1e02f` |
| `src/plates/people/f_idle.fbx` | 3D model | 2,959 kB | `fd68b33ea9e290dc` |
| `src/plates/people/maya.fbx` | 3D model | 609 kB | `8cbaf86576004b96` |
| `src/plates/people/maya_body_color.jpg` | picture | 222 kB | `d82371f9dfe1baed` |
| `src/plates/people/maya_body_normal.jpg` | picture | 207 kB | `e71ee2d09d3eb859` |
| `src/plates/people/maya_head_color.jpg` | picture | 210 kB | `b65f0e96ce038f09` |
| `src/plates/people/maya_head_normal.jpg` | picture | 179 kB | `a64d734851f0a02d` |
| `src/plates/people/maya_opacity_color.png` | picture | 799 kB | `15661c42ecce4c88` |
| `src/fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `src/fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `src/fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `src/fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `src/fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
| `audio/final-mix.flac` | other | 34,299 kB | `901c5b592b6701ea` |
| `audio/final-mix.m4a` | other | 7,718 kB | `9de75d4814cd9250` |
| `audio/narration.flac` | other | 5,352 kB | `24ab6104050f60a6` |
