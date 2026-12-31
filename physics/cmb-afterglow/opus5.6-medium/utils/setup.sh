#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64. Needs about 4 GB of disk for the whole build.
# Set NO_APT=1 if ffmpeg, node 22, python3-venv, curl, unzip and Chrome's system libraries are already there.
# Set NO_VOICE=1 to leave out the voice model (needed only for REMAKE=1).
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ # address, file, SHA-256
  mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg python3-venv curl unzip; }
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip models/chrome-headless-shell-linux64.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -x chrome-headless-shell-linux64/chrome-headless-shell ] || unzip -q models/chrome-headless-shell-linux64.zip
(cd src/web0 && npm ci)
[ -n "${NO_APT:-}" ] || (cd src/web0 && npx playwright-core install-deps chromium)
# Earth pictures for the satellite shot, from the three-globe package
mkdir -p src/web0/tex
for f in earth-blue-marble.jpg earth-night.jpg earth-water.png earth-topology.png; do cp src/web0/node_modules/three-globe/example/img/$f src/web0/tex/; done
cp src/web0/node_modules/three-globe/example/clouds/clouds.png src/web0/tex/
# The Planck sky as six cube faces
R=https://raw.githubusercontent.com/hannorein/planck_cmb_cubemaps/48d017266d614132119422867aa46f5ba852b1c3
i=0; for h in f072335a713e05e52c68566ca115174be3abff1a32db98ca2226854422451736 8b53f67c3a64de564bbe91ec8ccb1a3dfff9d5d52137f66377548a578ba212f7 4f53ce2d495112d282c48fd23ab5ed2212e60d9c3b5114a4a168a063938ab918 d6c4ef65b3b78a4dd3ea61e13ba87f13dc1adf07c1a71131eda80ebe543a93e5 f0cf8e43118d652c602b934dc3f6af1fbe7c4f6455ccf8127a1767ac62e1cc85 97dee8be4ba75a6aeac96e44dfd43f7e6ae3122269b1200657f5b36873764dc7; do
  get $R/${i}_cmb_planck_inp_1024.png inputs/planck/${i}_cmb_planck_inp_1024.png $h; i=$((i+1)); done
sha256sum -c inputs.sha256
python3 -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
get $R/kokoro-v1.0.onnx models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
get $R/voices-v1.0.bin models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
echo "setup finished"
