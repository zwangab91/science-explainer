# Inputs

| File | Where used | Download address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| inputs/8k_stars_milky_way.jpg | Milky Way glow (src/prep.py) | https://www.solarsystemscope.com/textures/ ("Stars + Milky Way", 8k). Not fetched from that page by us when packaging; a GitHub copy with the same SHA-256 is recorded at https://github.com/ebiederstadt/solar-system/blob/cbc736a6e8a1773c569725575e9138dedd586e94/assets/textures/8k_stars_milky_way.jpg | 1fd005ddd6d53364cc5106e0121b83fd3bca236b1503f6b51f5501d9d51eafaf | CC BY 4.0, Solar System Scope. Changed: resized, stars filtered out, recoloured | yes |
| inputs/hygdata_v41.csv | positions, brightness and colour of 90,810 stars (src/prep.py) | https://raw.githubusercontent.com/astronexus/HYG-Database/3bf37f4b2d5460e1278286320d1d62fab9b493c1/hyg/CURRENT/hygdata_v41.csv | d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd | CC BY-SA 4.0, HYG Database, Astronexus | yes, unchanged |
| inputs/Jost-wght.ttf | all on-screen text (src/film.py) | https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/jost/Jost%5Bwght%5D.ttf | 6343b70971000b04c5d401c96ae08ce371086135e999d5e1e1413039c0213076 | SIL Open Font License 1.1 (licenses/Jost-OFL.txt) | yes |
| downloads/kokoro-v1.0.onnx | narration, only when made again (src/tts.py) | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5 | see the model's page (Kokoro-82M) | no, setup.sh with VOICE=1 |
| downloads/voices-v1.0.bin | voice "af_heart", same use | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d | as above | no, setup.sh with VOICE=1 |
| downloads/whisper/ | optional transcript check (src/asr.py), not part of the film | https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | per file, in setup.sh | see the model's page | no, setup.sh with CHECK=1 |

Made for this film and included: recorded/voice/*.flac (the 40 narration lines), recorded/mix.flac (final sound, 24-bit), recorded/mix.m4a (the same sound as compressed in the published film), recorded/captions.srt.
No picture, clip, music or sound effect in the film comes from anywhere else.
