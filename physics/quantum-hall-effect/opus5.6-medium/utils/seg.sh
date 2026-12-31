# Order: vo.py, audio.py, srt.py, wave.py 0 22, wave.py B 56, wave2.py C 46, land.py, lanes.py, stair.py, one still.py run (makes flow caches), this file, finish.py
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['dur']*24))"); seq 0 $(((N-1)/120)) | xargs -P4 -I{} env LP_NUM_THREADS=1 python3 seg.py {} $N
