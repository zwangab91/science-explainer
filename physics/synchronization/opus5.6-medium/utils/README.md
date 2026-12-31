# Rebuild "Synchronization"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [synchronization-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/synchronization/opus5.6-medium/synchronization-rebuild.tar.gz) (65 MB, SHA-256 `b88dd92e6707b44635f698af9dfd85db3e30b3d3ea714b6d9a6ac16be43513d2`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `src/web/sim/a.bin` | binary data | 7,709 kB | `b6c6edc8b0ebd2e7` |
| `src/web/sim/cells.bin` | binary data | 4,224 kB | `973510eecd5fcea6` |
| `src/web/sim/f.bin` | binary data | 841 kB | `5c98bc1f65018c6b` |
| `src/web/sim/f10.bin` | binary data | 841 kB | `7183f8c321450f48` |
| `src/web/sim/fly.json` | large data file | 365 kB | `b9a8815dba587614` |
| `src/web/sim/heart_f.bin` | binary data | 461 kB | `5d40bd72dfc5cd01` |
| `src/web/sim/heart_n.bin` | binary data | 230 kB | `c9101feba37dec6e` |
| `src/web/sim/heart_v.bin` | binary data | 230 kB | `955d0c617c4058da` |
| `src/web/sim/huy.bin` | binary data | 35 kB | `58430ebd233f04ed` |
| `src/web/sim/o.bin` | binary data | 2,103 kB | `b1bd6f5ec498bbf9` |
| `src/web/sim/p.bin` | binary data | 403 kB | `d81c118422afd10b` |
| `src/web/sim/s.bin` | binary data | 96 kB | `58d1546af6518362` |
| `src/web/tex/dark.jpg` | picture | 167 kB | `7ed77aba41165625` |
| `src/web/tex/dark_b.jpg` | picture | 199 kB | `a5debc749d53349b` |
| `src/web/tex/mahog.jpg` | picture | 195 kB | `06077a7564365587` |
| `src/web/tex/mahog_b.jpg` | picture | 190 kB | `53e3522edf15077f` |
| `src/web/tex/pine.jpg` | picture | 209 kB | `3af71b69829977fb` |
| `src/web/tex/pine_b.jpg` | picture | 194 kB | `49cf4d89fd38bcb2` |
| `src/web/tex/plaster.jpg` | picture | 49 kB | `f3fded93e799fe30` |
| `src/web/tex/plaster_b.jpg` | picture | 145 kB | `cf8aea7190dc144a` |
| `recorded/mix.flac` | other | 43,707 kB | `cd16ba1ea85aca76` |
| `recorded/narration.flac` | other | 5,169 kB | `6f9e5fe19b932ec8` |
