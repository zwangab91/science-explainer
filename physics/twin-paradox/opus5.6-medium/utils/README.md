# Rebuild "The Twin Paradox"

Everything needed to make this film again, frame by frame. The film is drawn by the code here. No video generation model was used.

1. Download [twin-paradox-rebuild.tar.gz](https://storage.googleapis.com/science-explainer-films/physics/twin-paradox/opus5.6-medium/twin-paradox-rebuild.tar.gz) (96 MB, SHA-256 `2592e71e25b1e511b27b10fe3d291676234c772508e76d6512d61fae23a48a1f`) and unpack it. It holds the code you see in this folder plus the fonts, pictures, data and recorded sound.
2. On an empty Ubuntu 24.04, run [prepare-ubuntu.sh](../../../shared/prepare-ubuntu.sh) once as root.
3. Follow [BUILD.md](BUILD.md). It gives the commands in order, how long each step takes, what was tested against the published film, and what can differ.

[INPUTS.md](INPUTS.md) lists every outside file with its source and licence, including those that are fetched rather than shared. The exact tool versions are in [versions.txt](versions.txt). General notes are in [Rebuilding a film](../../../shared/REBUILDING.md).

## Files that are only in the download

| File | Kind | Size | SHA-256 (first 16) |
|---|---|---|---|
| `inputs.sha256` | other | 8 kB | `e3b967e240af1ee3` |
| `sound.log` | log | 1 kB | `df969cce94c70902` |
| `sound6.log` | log | 1 kB | `bdf6ec9b3dd2e2d4` |
| `src/takes/05d4ec889bd8d39a86c76940652fc5f2.mp3` | other | 407 kB | `5b2393aae9987600` |
| `src/takes/0f41050765c5bd84f56d1006dc62f5c8.mp3` | other | 105 kB | `19b77b2ddb281e3d` |
| `src/takes/1a478a782cb2d8d45bca4c7aa74b5781.mp3` | other | 370 kB | `edf182e9f1655230` |
| `src/takes/259f6778945ce45959e605da958ab8aa.mp3` | other | 293 kB | `abe2ac0446f4b7a7` |
| `src/takes/2ac03896c45821caa8de5d0c8dd1a0ca.mp3` | other | 422 kB | `2791dfff9818beb6` |
| `src/takes/386c4c4de252f285e94db1a6b4c1bf7e.mp3` | other | 767 kB | `1481f1f281bdaf31` |
| `src/takes/5a13aae75911d00508887c1aa83ab15b.mp3` | other | 161 kB | `5ce0e9cb2c21533f` |
| `src/takes/5c5b255c0f7d4bf2c9e5c9a9f9e07662.mp3` | other | 612 kB | `597ca2253eb3e7b1` |
| `src/takes/688bce7db3c260bd1706b9909c244997.mp3` | other | 307 kB | `e33968b4e2004194` |
| `src/takes/74722c9f9c7230f127ccc2f7c5d62949.mp3` | other | 270 kB | `f364e57d91ce380f` |
| `src/takes/7fe57b87850b9335756b89e3f18c8046.mp3` | other | 368 kB | `8434c2f6b2273b36` |
| `src/takes/929a1a11c009c4c1b9db3972005a9371.mp3` | other | 33 kB | `917bcc536ed8a246` |
| `src/takes/934958ee1457c8b32dc45ce2b6bfbe75.mp3` | other | 405 kB | `daf353c14a4e3689` |
| `src/takes/964fa225b455f607fc42d584508821e5.mp3` | other | 225 kB | `efe0c62d7e574877` |
| `src/takes/ae357ae739efb748e1e83674fe8f4d4d.mp3` | other | 252 kB | `22c2a0cc2da7c225` |
| `src/takes/b00da6e6af5feddeb75125976b31ea71.mp3` | other | 797 kB | `e9d644c6370e8014` |
| `src/takes/cbc05a47f8346017a7d50d9f0008dbb1.mp3` | other | 228 kB | `1ab665ad3e678d95` |
| `src/takes/d6ad0a6090e3187ee4236a1fe59a47b1.mp3` | other | 326 kB | `a4d95f39290ed354` |
| `src/takes/dc74b9fda88a80a532ec92e231cd8229.mp3` | other | 356 kB | `7904322e2c4bba11` |
| `src/takes/e54a182669d4956a0112c909644c6968.mp3` | other | 374 kB | `8491bd65a3d9800a` |
| `src/takes/ea1aee65b76f5d48657bdd741643a534.mp3` | other | 152 kB | `eb46821c679daf6d` |
| `src/takes/ea34985f18409b623058e1b9de3ce5e9.mp3` | other | 248 kB | `7c5f1ef3c866ce09` |
| `src/takes/f0e595e7df969ffe30794fb3eb965e55.mp3` | other | 882 kB | `a97594bfef81fb45` |
| `src/takes/f58a9a7154ae50d76d15f685be6185d6.mp3` | other | 103 kB | `da805f194bcb4b5e` |
| `src/takes/fa47aac6c4bcec75af55ade61cdf6677.mp3` | other | 175 kB | `fe57df2d18f93516` |
| `audio/film-sound.m4a` | other | 23,287 kB | `0fcadc278ab06075` |
| `audio/final-mix.flac` | other | 46,932 kB | `82f0c24c3716913f` |
| `audio/narration.flac` | other | 14,604 kB | `d9eb70e650bfef75` |
| `fonts/Inter-Regular.otf` | other | 605 kB | `be6d709dcb730dda` |
| `fonts/Inter-SemiBold.otf` | other | 624 kB | `bd68706b7bf8b3c5` |
| `fonts/JetBrainsMono-Regular.ttf` | font | 267 kB | `bb03b32b13f66bb7` |
| `fonts/fraunces-latin-300-italic.woff2` | font | 23 kB | `2e75a31f73baa1f1` |
| `fonts/fraunces-latin-300-normal.woff2` | font | 18 kB | `e3e7cc0a1ab66b9d` |
| `fonts/fraunces-latin-400-normal.woff2` | font | 18 kB | `1a95c6de23c78235` |
| `textures/earth-blue-marble.jpg` | picture | 1,462 kB | `228deba2e4b60014` |
| `textures/earth-night.jpg` | picture | 715 kB | `355ab23dd1323315` |
| `textures/earth-water.png` | picture | 430 kB | `3a8132db56aac4e6` |
