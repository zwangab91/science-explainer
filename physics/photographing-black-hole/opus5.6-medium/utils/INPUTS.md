# Inputs

Everything the film uses that was not written for it, plus the recorded results that ship with this package. `setup.sh` checks every checksum.

## Made by others

| File | Where used | Exact address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| `src/eht/csv/SR1_M87_2017_095_hi_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `1e7c2a63e79b1722dcc5d7fe73d8193309adec20c4e660b0659169ee66c63541` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_095_lo_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `e11231fbb09a29762dbb318a733be329a1dfea2ba2cad4e13a6208766b0134a8` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_096_hi_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `769e5ab12c47f3f4ad5da99e7ed44594111717e831c5aa5e4a5c366cfc0bd6b6` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_096_lo_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `fd4d1b39ab2e561f502d70c93667d67a525aa9ac4af432ceed01669e039911c5` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_100_hi_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `3e6f034e12212a862632e6242b26335e4b48c68cfa87647632834cd43714a353` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_100_lo_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `1dc51e3e31a840ec34de5b5ff4d8a6af0cbb73cd8c6db85e917366ed3ec7924a` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_101_hi_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `7710f9a5c830ded0749e4f52ced75438435faf8bfb0b6e11b9e3adec25489b92` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/eht/csv/SR1_M87_2017_101_lo_hops_netcal_StokesI.csv` | `src/eht/img.py`: the telescope measurements | https://github.com/eventhorizontelescope/2019-D01-01, commit 27ae76aacb9067a83388395c3826012b97aac371, folder `csv/` | `6411680cdd4a0b6a651b56c8ada9069ae49659935877ff7e03acb9b173a80bb2` | ODC-PDDL (public domain), `licenses/EHT-2019-D01-01-LICENSE.txt` | yes |
| `src/cache/earth-blue-marble.jpg` | the globe in `film.py`, the Earth above the Moon in `sdf.cpp` | https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz (SHA-256 `2c633a6c4ca0921985e01e8920c8b7f48485484f5fe664e4f6ec21107734e18f`), file `package/example/img/earth-blue-marble.jpg` (NASA Blue Marble) | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package, `licenses/three-globe-MIT.txt`; NASA picture | yes |
| `src/cache/night-sky.png` | starry skies in `eng.py`, `film.py` and `sdf.cpp` | same package, file `package/example/img/night-sky.png` | `7e1d5e780301e3a33bd79fd3ac414f7a742465f33ae4605abca743d43a3ab983` | package is MIT, but it does not say where this picture comes from | no, `setup.sh` fetches it |
| `src/fonts/cormorant-garamond-latin-500-italic.ttf` | title, quotes and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-500-italic.woff2`, unpacked to TTF | `cb1408260e52aa391f874b50089a232852014c1bf4ea656d6b15538c5617ad64` | SIL OFL 1.1, `licenses/CormorantGaramond-OFL.txt` | yes |
| `src/fonts/cormorant-garamond-latin-500-normal.ttf` | title, quotes and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-500-normal.woff2`, unpacked to TTF | `7305bfb75f8a742657cf7c3e826e0dfc2dbc685a8fac8f254a843bb9ae107f2e` | SIL OFL 1.1, `licenses/CormorantGaramond-OFL.txt` | yes |
| `src/fonts/cormorant-garamond-latin-600-normal.ttf` | title, quotes and large lettering | https://registry.npmjs.org/@fontsource/cormorant-garamond/-/cormorant-garamond-6.0.2.tgz, `files/cormorant-garamond-latin-600-normal.woff2`, unpacked to TTF | `1c076e57de46a878705a1df878ab4212215e0d996ce4a127d293de439a9b78fa` | SIL OFL 1.1, `licenses/CormorantGaramond-OFL.txt` | yes |
| `src/fonts/dejavu.ttf` | spare, for the sign ≥ (not in this film) | https://github.com/dejavu-fonts/dejavu-fonts/releases/download/version_2_37/dejavu-fonts-ttf-2.37.tar.bz2, `ttf/DejaVuSans.ttf` | `7da195a74c55bef988d0d48f9508bd5d849425c1770dba5d7bfc6ce9ed848954` | Bitstream Vera / DejaVu licence, `licenses/DejaVu.txt` | yes |
| `src/fonts/inter-ext.ttf` | spare, for the letter ħ (not in this film) | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-ext-400-normal.woff2`, unpacked to TTF | `73cae11a08cd8ff5287fcffaf506265a057c7da66c3d3ebf893e9f6ac8448b9c` | SIL OFL 1.1, `licenses/Inter-OFL.txt` | yes |
| `src/fonts/inter-greek-400-normal.ttf` | spare, for Greek letters (not in this film) | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-greek-400-normal.woff2`, unpacked to TTF | `fe39d426fbb48a92b3fd0253acc8d12b4aca1c27fb8566ae157b371f231dc535` | SIL OFL 1.1, `licenses/Inter-OFL.txt` | yes |
| `src/fonts/inter-latin-400-normal.ttf` | captions and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-400-normal.woff2`, unpacked to TTF | `253f4598e87e373847a3b37e31adef161f52d0ab82e06de658e87f0de860baa3` | SIL OFL 1.1, `licenses/Inter-OFL.txt` | yes |
| `src/fonts/inter-latin-500-normal.ttf` | captions and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-500-normal.woff2`, unpacked to TTF | `4f72af58344495955d46ec41fe08e46974ff57e9722d9f680d8e5dd3a17ec862` | SIL OFL 1.1, `licenses/Inter-OFL.txt` | yes |
| `src/fonts/inter-latin-600-normal.ttf` | captions and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, `files/inter-latin-600-normal.woff2`, unpacked to TTF | `8fbce8860d2bdf7744544449621c51ada483c7f47c472569a1238c7eaad97c26` | SIL OFL 1.1, `licenses/Inter-OFL.txt` | yes |
| `models/kokoro-v1.0.onnx` | `vo.py`: the voice, only with REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 | no, `setup.sh` fetches it |
| `models/voices-v1.0.bin` | the same (voice `af_heart`) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |

The web fonts were unpacked from WOFF2 to TTF. Unpacking them again gives the same letter shapes but perhaps not the same bytes, so use the included files.

## Made for this film, kept so that the slow or delicate steps can be skipped

| File | What it is | Remade by | SHA-256 |
|---|---|---|---|
| `src/cues.json` | start and end of every spoken sentence; the captions follow it | `vo.py` | `e50daebf6d46e8e2ff72286c91d7b3da2676cdbcabc66879ee08254aa8f830c6` |
| `src/cache/eht.npz` | the averaged M87 picture and the corrected measurements | `prep.py` | `65f0805f4aeb179b1c87bb0e9add6dc1dbb1948748fbed49f10682149b2a7a71` |
| `src/data/r_095_blob.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `37dabfa16873cda42bede56596fde9f5f309a1820c3a8f8e019649759df52105` |
| `src/data/r_095_disc.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `969a37ff6e8f43444458bfd3a408807ff9b73aca1244dfb9d1377236afe06030` |
| `src/data/r_095_two.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `a8850e4bdd330ccb6d1e3713051171633a7996345f3c8118a1966ef24414c301` |
| `src/data/r_096_blob.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `a7dadbd2b217f04ba04bd0fe4899149456b383d261d17b3e95c556d732f8d644` |
| `src/data/r_096_disc.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `2fa54c05310010a3460ed97e2297572154b0c7054ced52626f5f13e5ba537939` |
| `src/data/r_096_two.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `993d06e68113c9289ef47a5fbb20ea9a438742c0070c2f123dd9c9c71f83833b` |
| `src/data/r_100_blob.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `ad380470e25812715e14a2985ee0a857e8de781b9cbee0e4c6e31466fe6fbcfc` |
| `src/data/r_100_disc.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `06d5ee11a27d386f33ccae6949466b1fa4ee5c2217c04303f68430bc42ac9697` |
| `src/data/r_100_two.npz` | another observing day (in the sources sheet, not in the film) | `eht/runs.py` | `9bd153fc7bfb05b0131ef3eaea4fda6cc4fcecb3ac7661eb5a6a038fdeffdc45` |
| `src/data/r_101_blob.npz` | our picture from the 11 April 2017 data, with every step on the way | `eht/runs.py` | `8d59c3723c87f0e8e8842d478bf762c3d2caabffe96727eac7c8352744cc1c6d` |
| `src/data/r_101_disc.npz` | our picture from the 11 April 2017 data, with every step on the way | `eht/runs.py` | `5189bd0866df85934e79e3d6f5cf8a756e0f1266a4241d492404a41dd3def594` |
| `src/data/r_101_two.npz` | our picture from the 11 April 2017 data, with every step on the way | `eht/runs.py` | `7dd2318b23095fd9174afd5015deabf9e3ac0f12fe61bb9d739641004b71613c` |
| `src/data/r_sdisc_blob.npz` | the same program fed fake data from a plain disc | `eht/runs.py` | `9a886cef57f5d75dc5b134a34e445356a7595f9ba63438017542d2ebeb873797` |
| `src/data/r_sdisc_disc.npz` | the same program fed fake data from a plain disc | `eht/runs.py` | `af28b034670996f9b5ba612e988c4c888928b0cfcc8e0501d30ef3f57d538c59` |
| `src/data/r_sdisc_two.npz` | further test on fake data (in the sources sheet, not in the film) | `eht/runs.py` | `e0d737c3120475c9418adb6177be33e635568b16d898558fdf71a1a3fe85fe5b` |
| `src/data/r_sdisc_two2.npz` | further test on fake data (in the sources sheet, not in the film) | `eht/runs.py` | `b7090dfbd56eada65eed45278cb6c97575182bce21b39c0fc0d2a213f2ed8b7c` |
| `src/data/r_sring_disc.npz` | further test on fake data (in the sources sheet, not in the film) | `eht/runs.py` | `5873717a3680555309a9353db6242e3b49969120b34b806c6982d809ad790b87` |
| `src/data/r_stwo_disc.npz` | further test on fake data (in the sources sheet, not in the film) | `eht/runs.py` | `c614cad4c2aadfdae822d94de4a5109b445334ac56d7c2a796aba2d23decbbb0` |
| `audio/narration.flac` | the narration, 24 kHz, 16 bit | `vo.py` | `dbdea6f847ccddfe8b510597897f12353deb2701ebe43ff3bd98ed656df5f78c` |
| `audio/final-mix.flac` | the finished sound, 48 kHz, 24 bit | `audio.py` and ffmpeg | `cfcad603939ceadcd095b88f1f53b01a485cc9144f0af832237c12f98e0e27e8` |
| `audio/final-mix.m4a` | the finished sound as compressed in the published film | the last ffmpeg command | `7438d628710eb218695d43780378961d3b151c33129c0749e8afa81b28e8319e` |
| `audio/captions.srt` | the published captions | `srt.py` | `c036c3b0c3562808c5a838db11d8294d053d6571f66dd37d910d7bc28b3347c8` |
