#!/bin/bash
# Installs the pinned tools into this folder. Written for Ubuntu 24.04, x86_64, Python 3.13.
# NO_APT=1      ffmpeg, g++, python venv and curl are already there
# NO_VOICE=1    leave out the voice model, Blender and OpenMM (needed only for REMAKE=1). Saves about 2 GB.
# PYTHON=...    another Python 3.13
# The recorded molecular motion is a separate download because of its size. Put motion.tar (or its parts
# motion.tar.part1, motion.tar.part2) next to this script or one folder up, or set MOTION_URL to its address.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
S=; [ "$(id -u)" = 0 ] || S=sudo
get(){ mkdir -p "$(dirname "$2")"; [ -f "$2" ] || curl -fL --retry 3 -o "$2" "$1"; echo "$3  $2" | sha256sum -c -; }   # address, file, SHA-256
[ -n "${NO_APT:-}" ] || { $S apt-get update; $S apt-get install -y ffmpeg g++ python3-venv curl libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libsm6 libxkbcommon0; }
if [ ! -f sim/liquid_film.traj ]; then
  if [ -f motion.tar ]; then tar xf motion.tar; elif [ -f ../motion.tar ]; then tar xf ../motion.tar
  elif [ -f motion.tar.part1 ]; then cat motion.tar.part1 motion.tar.part2 | tar x; elif [ -f ../motion.tar.part1 ]; then cat ../motion.tar.part1 ../motion.tar.part2 | tar x
  elif [ -n "${MOTION_URL:-}" ]; then curl -fL --retry 3 "$MOTION_URL" | tar x
  else echo "motion.tar not found: see the top of this script. Without it the film can only be made with new simulations (REMAKE=1), which will not match the original."; fi
fi
[ -f sim/liquid_film.traj ] && sha256sum -c inputs.sha256 || grep -v traj inputs.sha256 | sha256sum -c -
"${PYTHON:-python3}" -m venv venv; venv/bin/pip install -q -r requirements.txt
if [ -z "${NO_VOICE:-}" ]; then
  venv/bin/pip install -q -r requirements-remake.txt; R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  get $R/kokoro-v1.0.onnx audio/kokoro-v1.0.onnx 7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5
  get $R/voices-v1.0.bin audio/voices-v1.0.bin bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d
fi
echo "setup finished"
