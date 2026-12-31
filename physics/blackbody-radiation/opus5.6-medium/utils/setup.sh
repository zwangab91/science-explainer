#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 2 GB of disk.
#   NO_APT=1    ffmpeg, node 22, python3-venv, curl, unzip and Chrome's system libraries are already there
#   NO_VOICE=1  leave out the voice model (needed only for REMAKE=1)
#   BLENDER=1   also fetch Blender 5.3.1 and the 3D person (needed only for PLATES=1; needs Python 3.13, see PYBL)
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip; }
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell.zip
(cd src/web && npm ci)
[ -n "${NO_APT:-}" ] || (cd src/web && $S npx playwright-core install-deps chromium)
sha256sum --quiet -c inputs.sha256
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
# star catalogue and Planck sky maps
get https://raw.githubusercontent.com/brettonw/YaleBrightStarCatalog/abffb3b7223ae37e879b0a3ff5b49ad06aed5576/bsc5-short.json models/bsc5-short.json 94b0581379ef9ea49f1ce664734a06d2fbbff2d7487f926acad3e9ef0960e0d8
P=https://raw.githubusercontent.com/hannorein/planck_cmb_cubemaps/48d017266d614132119422867aa46f5ba852b1c3
while read -r h f; do get $P/$f models/planck/$f $h; done <<'L'
f072335a713e05e52c68566ca115174be3abff1a32db98ca2226854422451736 0_cmb_planck_inp_1024.png
8b53f67c3a64de564bbe91ec8ccb1a3dfff9d5d52137f66377548a578ba212f7 1_cmb_planck_inp_1024.png
4f53ce2d495112d282c48fd23ab5ed2212e60d9c3b5114a4a168a063938ab918 2_cmb_planck_inp_1024.png
d6c4ef65b3b78a4dd3ea61e13ba87f13dc1adf07c1a71131eda80ebe543a93e5 3_cmb_planck_inp_1024.png
f0cf8e43118d652c602b934dc3f6af1fbe7c4f6455ccf8127a1767ac62e1cc85 4_cmb_planck_inp_1024.png
97dee8be4ba75a6aeac96e44dfd43f7e6ae3122269b1200657f5b36873764dc7 5_cmb_planck_inp_1024.png
L
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
if [ -n "${BLENDER:-}" ]; then
  ${PYBL:-python3.13} -m venv venv-blender; venv-blender/bin/pip install -q -r requirements-blender.txt
  A=https://raw.githubusercontent.com/microsoft/microsoft-rocketbox/0943055db6ec570bcef9f2c8b41c9e5467c808f9/Assets; T=Avatars/Adults/Female_Adult_14; D=src/plates/ppl
  get $A/$T/Export/Female_Adult_14.fbx $D/p.fbx 63d32ecd1fd6427050616fe3e2277011ea7442d019bb0b61dfdd5299587467f4
  get $A/Animations/all_animations_max_motextr_static/f_sit_chair_breathe_01.max.fbx $D/a_c_breathe_01.fbx 3ca0abad7b573b22b3b9684d96835ce8bdc956e11e7008f86d9c66d3eca38be7
  get $A/$T/Textures/f017_body_color.tga $D/f017_body_color.tga feed2c59b6c4eb2f673cd37d92392686867b4507adf4862c2c3e579f0df51b94
  get $A/$T/Textures/f017_head_color.tga $D/f017_head_color.tga c5805bb8b3a1c1ddae011696ee742747c9efefa4be5db4a059251c452031023a
  get $A/$T/Textures/f017_opacity_color.tga $D/f017_opacity_color.tga 2d72503c645408d279d691e2545eddb446b82db57a7519f537bb8fe33fde26aa
  get $A/$T/Textures/f017_head_normal.tga $D/f017_head_normal.tga 9205d45b4e7ae40050ea7f6587a264671eefe51dac0f43ea140ce6156400690d
  get $A/$T/Textures/f017_body_normal.tga $D/f017_body_normal.tga 7bf6a8d41d7453ec17a6fd744ecf9d3059bf657160c97bcdd30c7505d638b718
fi
echo "setup finished"
