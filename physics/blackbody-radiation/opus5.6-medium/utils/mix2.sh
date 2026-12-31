cd ~/film
ffmpeg -y -v error -i out/mix.wav -af "volume=6dB,alimiter=limit=0.78:attack=3:release=80:level=false" -ar 48000 out/m2.wav
