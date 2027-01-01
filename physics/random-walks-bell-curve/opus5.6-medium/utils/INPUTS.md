# Inputs

| File | Where used | Address | Licence | Included |
|---|---|---|---|---|
| data/NHANESraw.rda | heights of women | https://github.com/cran/NHANES (data/NHANESraw.rda), R package NHANES; survey by the US National Center for Health Statistics | package GPL-2 or later, survey data public domain | yes |
| data/morley.csv | Michelson's 100 measurements | https://github.com/vincentarelbundock/Rdatasets (csv/datasets/morley.csv) | historical data, R datasets package | yes |
| data/people/ | figures of people, standing pose baked from the avatars | https://github.com/microsoft/Microsoft-Rocketbox | MIT | yes |
| src/fonts/ | text | npm @fontsource/cormorant-garamond, @fontsource/inter (converted to TTF); DejaVu Sans 2.37 | SIL OFL 1.1; Bitstream Vera licence | yes |
| models/kokoro-v1.0.onnx, voices-v1.0.bin | narration (REMAKE only) | https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 | Apache 2.0 | no, setup.sh fetches them |

SHA-256 sums of all included inputs: inputs.sha256. Everything else is made by the code in `src/`.
