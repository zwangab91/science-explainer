#!/usr/bin/env bash
# Installs pinned packages and downloads what is not in the archive. Run once.
# Needs about 25 GB of free disk (the world population map unpacks to 6.7 GB, its working files take more).
#   NO_APT=1    skip the system packages      NO_VOICE=1  skip the voice model (the recorded narration is included)
#   NO_MAP=1    skip the 2.4 GB population map (enough for the square, the forks and the letters, not for the map shots)
#   GPT2=1      also fetch the 548 MB language model (only needed to recompute the letter figures, which are included)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT"; mkdir -p tools/models tools/data
if [ "${NO_APT:-0}" != 1 ]; then S=; [ "$(id -u)" = 0 ] || S=sudo; $S apt-get update -q; $S apt-get install -y -q ffmpeg g++ curl unzip xz-utils pkg-config libcairo2-dev python3 python3-venv python3-dev libnss3 libnspr4 libdbus-1-3 libatk1.0-0t64 libatk-bridge2.0-0t64 libatspi2.0-0t64 libx11-6 libxcomposite1 libxdamage1 libxext6 libxfixes3 libxrandr2 libgbm1 libxcb1 libxkbcommon0 libasound2t64; fi
get(){ # address file sha256
  if [ -f "$2" ] && echo "$3  $2" | sha256sum -c --status; then return; fi
  curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c; }
if ! node -v 2>/dev/null | grep -q '^v22'; then
  get https://nodejs.org/dist/v22.24.0/node-v22.24.0-linux-x64.tar.gz tools/node.tgz 041b90ba23e6cdf953295aa9eb437e4eba1e161eb492d52b63c1860ae428a463
  [ -d tools/node ] || { mkdir tools/node; tar xzf tools/node.tgz -C tools/node --strip-components=1; }; fi
export PATH="$ROOT/tools/node/bin:$PATH"
[ -d tools/venv ] || "${PYTHON:-python3}" -m venv tools/venv
tools/venv/bin/python -m pip install -q -r requirements.txt
(cd src/web && npm ci --no-audit --no-fund)
get https://storage.googleapis.com/chrome-for-testing-public/159.0.8154.112/linux64/chrome-headless-shell-linux64.zip tools/chrome.zip 698e182d4e1144476a76e1453057a7cd8b4a5532270ff8813942df620b02a802
[ -d tools/chrome-headless-shell-linux64 ] || unzip -q tools/chrome.zip -d tools
if [ "${NO_VOICE:-0}" != 1 ]; then K=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $K/kokoro-v1.0.onnx tools/models/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $K/voices-v1.0.bin tools/models/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d; fi
if [ "${NO_MAP:-0}" != 1 ]; then
  get https://geodata-eu-central-1-kontur-public.s3.amazonaws.com/kontur_datasets/kontur_population_20231101.gpkg.gz tools/data/k.gpkg.gz c2bab6da398bb29559b1d6c1333537a6066d299f657329d39b93754717e3bc74
  [ -f tools/data/k.gpkg ] || { gunzip -c tools/data/k.gpkg.gz > tools/data/k.tmp; mv tools/data/k.tmp tools/data/k.gpkg; }; fi
if [ "${GPT2:-0}" = 1 ]; then H=https://s3.amazonaws.com/models.huggingface.co/bert
  get $H/gpt2-pytorch_model.bin tools/data/gpt2-pytorch_model.bin 7c5d3f4b8b76583b422fcb9189ad6c89d5d97a094541ce8932dce3ecabde1421
  get $H/gpt2-vocab.json tools/data/gpt2-vocab.json 196139668be63f3b5d6574427317ae82f612a97c5d1cdaf36ed2256dbf636783
  get $H/gpt2-merges.txt tools/data/gpt2-merges.txt 1ce1664773c50f3e0cc8842619a93edc4624525b728b188a9e0be33b7726adc5; fi
echo "setup done"
