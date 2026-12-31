#!/bin/bash
# Installs the tools and compiles the C++ parts. Ubuntu 24.04, run as root (or with sudo).
#   NO_APT=1        skip the system packages
#   WITH_VOICE=1    also fetch the voice model (354 MB), needed only to record the narration again
#   WITH_WEATHER=1  also fetch the weather model and its libraries, needed only to run the forecasts again
set -e
cd "$(dirname "$0")"
[ "$NO_APT" = 1 ] || { apt-get update -qq; apt-get install -y -qq ffmpeg g++ libegl1 libgl1-mesa-dri flac curl python3-venv; }
[ -d env-film ] || python3 -m venv env-film
env-film/bin/pip install -q -r requirements-film.txt
( cd src/film; mkdir -p cache audio seg out
  g++ -std=c++17 -O3 -march=native -ffast-math -shared -fPIC pt.cpp -o pt.so
  g++ -O3 -shared -fPIC dp.cpp -o libdp.so
  g++ -O3 -ffast-math -march=native -fopenmp -shared -fPIC crowd.cpp -o libcrowd.so )
if [ "$WITH_VOICE" = 1 ]; then
  mkdir -p models; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
  for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f models/$f ] || curl -fL -o models/$f $B/$f; done
  (cd models; sha256sum -c ../models.sha256)
fi
if [ "$WITH_WEATHER" = 1 ]; then
  [ -d env-weather ] || python3 -m venv env-weather
  env-weather/bin/pip install -q -r requirements-weather.txt
  f=deterministic_2_8_deg.pkl; [ -f src/wx/$f ] || curl -fL -o src/wx/$f https://storage.googleapis.com/neuralgcm/models/v1/$f
  (cd src/wx; sha256sum -c ../../weather.sha256)
fi
