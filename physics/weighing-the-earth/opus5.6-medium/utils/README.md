# Rebuild "Weighing the Earth"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [weighing-the-earth-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/weighing-the-earth/opus5.6-medium/weighing-the-earth-rebuild.tar.gz) (95 MB, SHA-256 `1c377bee62d80c90799377c4145031e9fac3ff2071d5ec28f3d430dc04605f8d`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/web/m/day_arm.png` | picture | 157 kB | `7a53ecd246d0bcb3` |
| `src/web/m/day_case.png` | picture | 958 kB | `c7ab223a609b971b` |
| `src/web/m/day_panel.png` | picture | 139 kB | `7c5cf37e5e72e917` |
| `src/web/m/day_room.png` | picture | 4,115 kB | `d05d5a5aaad14e78` |
| `src/web/m/day_tel.png` | picture | 254 kB | `cdc9c346f5157208` |
| `src/web/m/day_wts.png` | picture | 868 kB | `48a374890e60b2bf` |
| `src/web/m/lamp_arm.png` | picture | 142 kB | `1eb729b20a243a5a` |
| `src/web/m/lamp_case.png` | picture | 833 kB | `dfed53e2f697ae14` |
| `src/web/m/lamp_panel.png` | picture | 151 kB | `69315775111e80fc` |
| `src/web/m/lamp_room.png` | picture | 3,860 kB | `affee0aca50393c6` |
| `src/web/m/lamp_tel.png` | picture | 183 kB | `8e1899f5fa8ed4cf` |
| `src/web/m/lamp_wts.png` | picture | 806 kB | `0928d857814b64c8` |
| `src/web/m/man.glb` | 3D model | 2,512 kB | `2063d55607267526` |
| `src/web/m/schie.bin` | binary data | 2,359 kB | `f2ad7a7ef956c389` |
| `src/web/m/shed.glb` | 3D model | 2,177 kB | `1460a94611a81126` |
| `src/web/tex/dark.jpg` | picture | 167 kB | `7ed77aba41165625` |
| `src/web/tex/dark_b.jpg` | picture | 199 kB | `a5debc749d53349b` |
| `src/web/tex/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `src/web/tex/earth-topology.png` | picture | 378 kB | `839b12da2e4dd346` |
| `src/web/tex/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
| `src/web/tex/earth_clouds_1024.png` | picture | 260 kB | `7d3b82ef6b3feb50` |
| `src/web/tex/ivory.jpg` | picture | 57 kB | `064f980de2f2519d` |
| `src/web/tex/lead.jpg` | picture | 113 kB | `141f41ddb6987b6c` |
| `src/web/tex/lead_b.jpg` | picture | 170 kB | `03aaa587cee19b7e` |
| `src/web/tex/lead_r.jpg` | picture | 96 kB | `001d0b07b566a534` |
| `src/web/tex/mahog.jpg` | picture | 195 kB | `06077a7564365587` |
| `src/web/tex/mahog_b.jpg` | picture | 190 kB | `53e3522edf15077f` |
| `src/web/tex/moon_1024.jpg` | picture | 238 kB | `fcb0f1f5548e6e18` |
| `src/web/tex/pine.jpg` | picture | 209 kB | `3af71b69829977fb` |
| `src/web/tex/pine_b.jpg` | picture | 194 kB | `49cf4d89fd38bcb2` |
| `src/web/tex/plaster.jpg` | picture | 49 kB | `f3fded93e799fe30` |
| `src/web/tex/plaster_b.jpg` | picture | 145 kB | `cf8aea7190dc144a` |
| `src/web/tex/sand.jpg` | picture | 482 kB | `6e83cb9420be1555` |
| `src/web/tex/sand_b.jpg` | picture | 692 kB | `5ae05bdf5120963d` |
| `src/in/rocketbox/b04.fbx` | 3D model | 506 kB | `eb550af41c5a3db4` |
| `src/in/rocketbox/b07.fbx` | 3D model | 487 kB | `efe9d0cda6fa6f9c` |
| `src/in/rocketbox/m015_body_color.tga` | other | 12,583 kB | `cb5e2a26dbd67f2e` |
| `src/in/rocketbox/m015_body_normal.tga` | other | 12,583 kB | `00772b8335ca947d` |
| `src/in/rocketbox/m018_head_color.tga` | other | 12,583 kB | `2e25f8fd67c914a5` |
| `src/in/rocketbox/m018_head_normal.tga` | other | 12,583 kB | `23fad7841cbb211a` |
| `recorded/mix.flac` | other | 42,301 kB | `71c1c40866a32709` |
| `recorded/narration.flac` | other | 6,245 kB | `cf60caa505b354d5` |
