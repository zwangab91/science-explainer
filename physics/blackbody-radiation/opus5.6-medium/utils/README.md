# Rebuild "Blackbody Radiation"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [blackbody-radiation-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/blackbody-radiation/opus5.6-medium/blackbody-radiation-rebuild.tar.gz) (87 MB, SHA-256 `e330531db899c354156d2548e7c24674ff1d2b9ecc9f72cdbefbfc5918ce2f56`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 6 kB | `4cfc7ff39fefeed9` |
| `plates-packed/i_h0.xz` | other | 1,605 kB | `91fc60796992673b` |
| `plates-packed/i_h1.xz` | other | 1,544 kB | `7816cf0e64636078` |
| `plates-packed/i_h2.xz` | other | 1,573 kB | `74649b122d37df3b` |
| `plates-packed/i_h3.xz` | other | 1,497 kB | `2efb313feb36883b` |
| `plates-packed/i_h4.xz` | other | 1,506 kB | `076f953c726fb3f6` |
| `plates-packed/i_h5.xz` | other | 1,258 kB | `7ad51a8ad0f7263c` |
| `plates-packed/i_lamp.xz` | other | 2,763 kB | `ace0cb0588705bbd` |
| `plates-packed/k_black.xz` | other | 4,229 kB | `2f6ea7cee2ad8c74` |
| `plates-packed/k_blue.xz` | other | 4,530 kB | `801621c43fbecfac` |
| `plates-packed/k_clay.xz` | other | 4,474 kB | `ae2f5755309861ae` |
| `plates-packed/k_lamp.xz` | other | 4,410 kB | `7efcd59cebf9069f` |
| `plates-packed/k_shiny.xz` | other | 4,507 kB | `b7a17d77b18936b4` |
| `plates-packed/k_walls.xz` | other | 3,780 kB | `2096116e884a0e8a` |
| `plates-packed/k_white.xz` | other | 4,343 kB | `2518b8e40f9110d9` |
| `plates-packed/t_cup.xz` | other | 2,482 kB | `58786412ee087f85` |
| `plates-packed/t_lamp.xz` | other | 3,174 kB | `8bd4317d1634ea61` |
| `plates-packed/t_person.xz` | other | 3,279 kB | `8bea3a375ae78da1` |
| `plates-packed/t_room.xz` | other | 2,821 kB | `67833d1d8ebd5307` |
| `plates-packed/t_spoon.xz` | other | 1,187 kB | `84df4b1b6c2ebbf7` |
| `plates-packed/t_table.xz` | other | 3,015 kB | `3f5549502666bfa2` |
| `plates-packed/t_tea.xz` | other | 608 kB | `5acfb13424811c3b` |
| `plates-packed/t_therm.xz` | other | 2,235 kB | `9e8a97a03e5ca9cd` |
| `audio/final-mix.flac` | other | 19,242 kB | `76f37b12462bb69d` |
| `audio/narration.flac` | other | 5,668 kB | `05f7333fde7a8cc7` |
| `fonts/Inter-Medium.otf` | other | 622 kB | `1e65171fccd6f445` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/InterDisplay-Medium.otf` | other | 618 kB | `cf438d4cd4979fda` |
| `fonts/InterDisplay-Regular.otf` | other | 603 kB | `42263268dce7a121` |
| `fonts/InterDisplay-SemiBold.otf` | other | 619 kB | `12aec2b9f93d2c7a` |
