# Inputs
Everything not listed here is made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| Microsoft Rocketbox people and movement clips (16 people, 2 walks, 2 idles; the list is in `src/conv.py`) | the crowd | https://github.com/microsoft/Microsoft-Rocketbox, commit 0943055db6ec570bcef9f2c8b41c9e5467c808f9 | see commit | MIT | the posed result, `src/web/a/p*.bin` and `p*.png`; the originals are not |
| fraunces-latin-500-normal.woff2 | titles | npm @fontsource/fraunces (version in package-lock.json) | 66bd9320d789886cb764403fc1c9b935f99691ab9e61f1b8bbf7c6d14b5444e3 | SIL OFL 1.1 | no, npm ci |
| inter-latin-500-normal.woff2 | labels | npm @fontsource/inter | 7cf76116ec98713cdf6e3b7e3c712abe1d294b05133da7002dc88a75a8f01865 | SIL OFL 1.1 | no, npm ci |
| inter-latin-600-normal.woff2 | labels | npm @fontsource/inter | 0b0d840f821fa16aafc28424001a07ceec54bf3ee0d28197ede3e3c092fa6809 | SIL OFL 1.1 | no, npm ci |
| three.js 0.188.0 | 3D drawing | npm three | in package-lock.json | MIT | no, npm ci |
| Chrome headless shell 159.0.8154.112 | draws the frames | address in setup.sh | in setup.sh | Chrome for Testing terms | no, setup.sh |
| Kokoro voice model and voices | narration, voice af_heart | address in setup.sh | in setup.sh | Apache 2.0 | no, setup.sh |
