# Rebuild "Brownian Motion"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [brownian-motion-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/brownian-motion/opus5.6-medium/brownian-motion-rebuild.tar.gz) (147 MB, SHA-256 `6b40d5271a23c7f768d2ff6af98b809626525b72465be85ee4c006df8a5b8eaa`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 5 kB | `ec2d708ea413f285` |
| `src/rocketbox.sha256` | other | 5 kB | `9e3d45e12ebd66ea` |
| `src/web/a/f_idle.fbx` | 3D model | 2,959 kB | `fd68b33ea9e290dc` |
| `src/web/a/m_idle.fbx` | 3D model | 2,419 kB | `818cc185af213905` |
| `src/web/a/p0.fbx` | 3D model | 609 kB | `8cbaf86576004b96` |
| `src/web/a/p0.png` | picture | 962 kB | `dec6d623372957f1` |
| `src/web/a/p1.fbx` | 3D model | 636 kB | `a1a0debc6851d0ff` |
| `src/web/a/p1.png` | picture | 1,023 kB | `5ccbffdeff981462` |
| `src/web/a/p2.fbx` | 3D model | 530 kB | `ba3d6050d57d806b` |
| `src/web/a/p2.png` | picture | 926 kB | `b4e9edddc576e3c5` |
| `src/web/a/p3.fbx` | 3D model | 592 kB | `faaa677ad270784b` |
| `src/web/a/p3.png` | picture | 970 kB | `72af38b12138b1a7` |
| `src/web/a/p4.fbx` | 3D model | 540 kB | `1c65e292e9057a23` |
| `src/web/a/p4.png` | picture | 876 kB | `4f355e35a700d7d0` |
| `src/web/a/p5.fbx` | 3D model | 514 kB | `7064a9f50c95975c` |
| `src/web/a/p5.png` | picture | 1,187 kB | `8586da59c150460b` |
| `src/web/a/p6.fbx` | 3D model | 536 kB | `cd0e17505d7b4148` |
| `src/web/a/p6.png` | picture | 1,071 kB | `7fb29c1bb6c768dc` |
| `src/web/a/p7.fbx` | 3D model | 516 kB | `acad3095ae886a58` |
| `src/web/a/p7.png` | picture | 849 kB | `4dde097bab1c22a6` |
| `src/audio/mix.flac` | other | 33,499 kB | `abc6c2d49c7683de` |
| `src/audio/vo.flac` | other | 5,434 kB | `642787b186f314fc` |
| `src/sim/ball.ball` | other | 13 kB | `7a7ae8edb07dc3e6` |
| `src/sim/ball.hit` | other | 183 kB | `ef90fdb18dc454e5` |
| `src/sim/ball.pos.xz` | other | 37,336 kB | `68aea3852561e58d` |
| `src/sim/coarse.ball` | other | 15 kB | `65aa8fa26d84790b` |
| `src/sim/coarse.hit` | other | 2 kB | `f817b6c19676867f` |
| `src/sim/coarse.pos.xz` | other | 278 kB | `24cb5d50e187f2a2` |
| `src/sim/fine.ball` | other | 15 kB | `1716f9bfb94cdc4b` |
| `src/sim/fine.hit` | other | 16 kB | `8b160655806f141c` |
| `src/sim/fine.pos.xz` | other | 2,838 kB | `069ed7e315bbb677` |
| `src/sim/share.ball` | other | 12 kB | `aaf33500caf277b1` |
| `src/sim/share.hit` | other | 45 kB | `4da6605c5f55171e` |
| `src/sim/share.pos.xz` | other | 1,903 kB | `b57f22ecdeeaf056` |
| `src/sim/water2.C.xz` | other | 3,070 kB | `ea6b4747c76fb923` |
| `src/sim/water2.O.xz` | other | 37,138 kB | `78db5d58ca05ed74` |
| `src/plates/desk.png` | picture | 2,617 kB | `7a0be32d56c428d8` |
| `src/plates/drop.png` | picture | 1,825 kB | `8df9c65395a1310a` |
| `src/plates/glass.png` | picture | 1,873 kB | `85723456d00b0814` |
| `src/plates/perrin.png` | picture | 1,849 kB | `c09c9c58eff7d366` |
| `src/plates/spoon.png` | picture | 2,067 kB | `c59437c5a34ddbb8` |
| `src/plates/tray.png` | picture | 2,533 kB | `e587fc2e10723990` |
| `src/fonts/cormorant-garamond-latin-400-italic.ttf` | font | 89 kB | `7ee0a9b067f813dc` |
| `src/fonts/cormorant-garamond-latin-400-normal.ttf` | font | 86 kB | `25783352675a4126` |
| `src/fonts/cormorant-garamond-latin-500-italic.ttf` | font | 89 kB | `cb1408260e52aa39` |
| `src/fonts/cormorant-garamond-latin-500-normal.ttf` | font | 86 kB | `7305bfb75f8a7426` |
| `src/fonts/cormorant-garamond-latin-600-italic.ttf` | font | 89 kB | `5c750663bb0fa453` |
| `src/fonts/cormorant-garamond-latin-600-normal.ttf` | font | 86 kB | `1c076e57de46a878` |
| `src/fonts/dejavu.ttf` | font | 757 kB | `7da195a74c55bef9` |
| `src/fonts/inter-ext.ttf` | font | 82 kB | `73cae11a08cd8ff5` |
| `src/fonts/inter-greek-400-normal.ttf` | font | 15 kB | `fe39d426fbb48a92` |
| `src/fonts/inter-greek-500-normal.ttf` | font | 15 kB | `6be5d3f8a274b7d2` |
| `src/fonts/inter-greek-600-normal.ttf` | font | 15 kB | `f10f166d5f9cf7e4` |
| `src/fonts/inter-latin-400-normal.ttf` | font | 67 kB | `253f4598e87e3738` |
| `src/fonts/inter-latin-500-normal.ttf` | font | 67 kB | `4f72af5834449595` |
| `src/fonts/inter-latin-600-normal.ttf` | font | 67 kB | `8fbce8860d2bdf77` |
