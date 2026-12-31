# Inputs

The star, the ground, the astronaut, the city, the diagrams, the music and the sound effects are all made by the code in `src/`.

| File | Where used | Address | SHA-256 | Licence | Included |
|---|---|---|---|---|---|
| eso0932a.jpg | the Milky Way in every sky (src/prep.py) | ESO picture eso0932a, 6000 x 3000 JPEG, https://www.eso.org/public/images/eso0932a/ (same file, by checksum: https://raw.githubusercontent.com/clovercharms/cloverfield/main/assets/eso0932a.jpg) | `60400c92c54b7c1bd12299c69e83b16e5b6256e7dabacc478c021758ecd28179` | CC BY 4.0, credit ESO/S. Brunier | yes, `inputs/` |
| hygdata_v41.csv | position, brightness and colour of 101,234 stars (src/prep.py) | https://raw.githubusercontent.com/astronexus/HYG-Database/3bf37f4b2d5460e1278286320d1d62fab9b493c1/hyg/CURRENT/hygdata_v41.csv | `d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd` | CC BY-SA 4.0, HYG Database, astronexus | no (33 MB), `setup.sh` fetches it |
| earth-blue-marble.jpg | Earth in the side-on diagram | npm package three-globe 2.45.7, https://registry.npmjs.org/three-globe/-/three-globe-2.45.7.tgz, folder example/img | `228deba2e4b600146bdcb6cfa359b8ead6aacc2b1c13550a29cd82824cfa1c01` | MIT package; picture believed to be NASA Blue Marble, public domain | yes, `inputs/` |
| fraunces-latin-300-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files, fraunces-latin-300-normal.woff2 unpacked to TTF with fonttools | `fb3a63df98912c30830635ff6917a3cd536b760117c7f7ec4f1d2ec3de9ded48` | SIL OFL 1.1 | yes, `fonts/` |
| fraunces-latin-400-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files, fraunces-latin-400-normal.woff2 unpacked to TTF with fonttools | `4ad4daa8ee1aaa5ea6e7a8c29d4a8f52449ede04a06480968ba1810774ffc36f` | SIL OFL 1.1 | yes, `fonts/` |
| fraunces-latin-600-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/fraunces/-/fraunces-6.0.3.tgz, folder files, fraunces-latin-600-normal.woff2 unpacked to TTF with fonttools | `5d10dad2f96839048f778781c0ffdfffc220d55a6043ce780ad2c685c1b733e0` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-400-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-400-normal.woff2 unpacked to TTF with fonttools | `6b5df1ce8c43e6c7695cdd7ee791e81616d4f82cd8e01ea16de15636978f1922` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-500-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-500-normal.woff2 unpacked to TTF with fonttools | `ff6bc169dde1eabf61468a3c802f082c8b68c34c7a8bbc676cd8d1542c176e94` | SIL OFL 1.1 | yes, `fonts/` |
| inter-latin-600-normal.ttf | titles and labels | https://registry.npmjs.org/@fontsource/inter/-/inter-6.0.2.tgz, folder files, inter-latin-600-normal.woff2 unpacked to TTF with fonttools | `cd5bb481d2efb48321d97c66188c76b58945c49be07621b1a280a98ffabb9a91` | SIL OFL 1.1 | yes, `fonts/` |
| kokoro-v1.0.onnx | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx | `7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5` | Apache 2.0 (Kokoro-82M weights) | no, `setup.sh` fetches it |
| voices-v1.0.bin | narration voice (af_heart), only for REMAKE=1 | https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin | `bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d` | Apache 2.0 | no, `setup.sh` fetches it |

`audio/` holds what the film itself was made with: the 33 recorded narration lines, the final mix (FLAC), the compressed sound taken from the published film (m4a) and the captions.
The checksums of every included input are in `inputs.sha256`.
