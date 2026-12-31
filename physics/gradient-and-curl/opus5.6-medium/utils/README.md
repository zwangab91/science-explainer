# Rebuild "Gradient and Curl"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [gradient-and-curl-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/gradient-and-curl/opus5.6-medium/gradient-and-curl-rebuild.tar.gz) (45 MB, SHA-256 `4540b742c962a15e9ba22c139fdfe40ffb6a6eebb6844e793c633918868ffae1`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 4 kB | `30735ed914f06ee7` |
| `audio/final-mix.flac` | other | 39,359 kB | `967b445d9b67a9fc` |
| `audio/narration/c1.flac` | other | 63 kB | `17ee809dc4d9d116` |
| `audio/narration/c10.flac` | other | 141 kB | `5e360717da74ec7a` |
| `audio/narration/c2.flac` | other | 143 kB | `27de6f3d99f8ff06` |
| `audio/narration/c3.flac` | other | 91 kB | `34c131904983ab24` |
| `audio/narration/c4.flac` | other | 82 kB | `7190d55e9aac4f41` |
| `audio/narration/c5.flac` | other | 103 kB | `b960f3bcee0c37e3` |
| `audio/narration/c5b.flac` | other | 138 kB | `721370de6d1242a3` |
| `audio/narration/c6.flac` | other | 142 kB | `ee3986014e668479` |
| `audio/narration/c7.flac` | other | 176 kB | `92ae5fc66a506ddc` |
| `audio/narration/c8.flac` | other | 122 kB | `bba7e60bbbdf49f7` |
| `audio/narration/c9.flac` | other | 199 kB | `87962ea12db18725` |
| `audio/narration/g1.flac` | other | 143 kB | `5612bbcb018c29af` |
| `audio/narration/g10.flac` | other | 91 kB | `f764c08fd12b2b8d` |
| `audio/narration/g2.flac` | other | 39 kB | `e9e46f00731b03fb` |
| `audio/narration/g3.flac` | other | 163 kB | `e32f6e207c40179a` |
| `audio/narration/g4.flac` | other | 71 kB | `e503cd2b92de85d2` |
| `audio/narration/g5.flac` | other | 53 kB | `baa500341139386e` |
| `audio/narration/g6.flac` | other | 165 kB | `ae647b66de446f9c` |
| `audio/narration/g7.flac` | other | 105 kB | `9813204ca6ce23ab` |
| `audio/narration/g8.flac` | other | 119 kB | `ef1335cf45311919` |
| `audio/narration/g9.flac` | other | 155 kB | `e162ae2d5b1bdf33` |
| `audio/narration/h1.flac` | other | 86 kB | `7090f6ad3df1e718` |
| `audio/narration/h2.flac` | other | 102 kB | `5423501c243b0a46` |
| `audio/narration/h3.flac` | other | 70 kB | `46e550dea9ec363f` |
| `audio/narration/h4.flac` | other | 95 kB | `755a3c6596bc16de` |
| `audio/narration/h5.flac` | other | 166 kB | `b1ed0b6b4fb0f6ff` |
| `audio/narration/h6.flac` | other | 104 kB | `31b35ada032ccc97` |
| `audio/narration/p1.flac` | other | 81 kB | `5172b8491d2e5bf2` |
| `audio/narration/p2.flac` | other | 136 kB | `0c6591dbbfc63624` |
| `audio/narration/p3.flac` | other | 172 kB | `5101677d9d9bb465` |
| `audio/narration/p4.flac` | other | 161 kB | `a2ea52782981a4b8` |
| `audio/narration/p5.flac` | other | 166 kB | `a1991df1583c9a2f` |
| `audio/narration/p6.flac` | other | 95 kB | `e5080b189401dc9e` |
| `audio/narration/r1.flac` | other | 142 kB | `7a667d354d7ee55a` |
| `audio/narration/r2.flac` | other | 87 kB | `aec6665f0fe58ef3` |
| `audio/narration/r3.flac` | other | 69 kB | `d87658c58989d9c8` |
| `audio/narration/t1.flac` | other | 63 kB | `380b918755966044` |
| `audio/narration/t2.flac` | other | 200 kB | `0e1dddecc52144ec` |
| `audio/narration/t3.flac` | other | 111 kB | `a50572b6678952f9` |
| `audio/narration/t4.flac` | other | 77 kB | `93e055c5ce8863b3` |
| `audio/narration/t5.flac` | other | 72 kB | `63e434a726515bb3` |
| `fonts/Corm.ttf` | font | 1,196 kB | `b20b7d9626dd956b` |
| `fonts/Inter.ttf` | font | 877 kB | `29160a80ff49ddca` |
