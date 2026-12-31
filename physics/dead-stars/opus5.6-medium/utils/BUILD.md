# Rebuilding "What Holds Up a Dead Star?"

No video generation model is used. Every frame is drawn by this Python and GLSL code, on an ordinary processor. Random numbers have fixed seeds.

Tested on Ubuntu 24.04, 4 cores, no graphics card. See versions.txt. A different version of Mesa (the software renderer) or FFmpeg can change pixels slightly.

```
sudo apt-get update && sudo apt-get install -y ffmpeg libegl1 libgl1-mesa-dri python3-pip
pip install -r requirements.txt
tar xzf source.tar.gz && cd dead-stars     # run everything from this folder
```

Shortest route, using the recorded voice, mix and prepared pictures (about 20 minutes):

```
mkdir -p seg out
ffmpeg -i audio/final.flac -c:a pcm_s16le audio/final.wav
bash seg.sh        # draws 6,924 frames in 58 parts, 4 at a time; skips parts that exist
bash asm.sh        # writes out/film.mp4 (captions from out/film.srt)
```

From the very start, before those steps:

```
python3 phys.py            # star models; prints the numbers used in the film (under 1 min)
python3 sky.py             # stars and Milky Way (under 1 min)
python3 nyc2.py && python3 nyc3.py   # New York; needs the internet (about 2 min)
mkdir -p models cache      # put the speech model here, see INPUTS.md
python3 vo.py              # voice and cues.json (about 3 min)
python3 splice.py          # re-records three lines, writes audio/vo2.wav and patch.json
python3 audio.py           # music and effects, writes audio/mix.wav (about 1 min)
bash master.sh             # writes audio/final.wav
python3 srt.py             # captions
```

To look at single frames: `python3 -W ignore shot.py out.jpg d1:4 g3:6` (scene name, seconds into it).
