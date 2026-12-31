# Fact-check calculations: fourier-transform
Written by the fact-checker (Claude, Opus 5.6), separate from the film's own code. Needs Python 3 with numpy, scipy and Pillow. PATH is the film's unpacked `src` folder, the one that holds `data/` and `dsp.py`.

- `recalculation.py`: the winding disc, the song matcher, the heat ring, the treble clef, the photo and the ear map. Run `python3 -I recalculation.py PATH`. Result: every number on screen comes out the same (240 peaks, 1,817 pairs, 69 in line against 13, 993 songs with a match, 36 of 60 peaks, 41.5 dB for 1 wave in 25). Output in `recalculation-result.txt`.
- `sound_test.py`: measures the notes in the finished soundtrack, runs the matcher on it, and tries singers in the same and in another key. Run `ffmpeg -i FILM.mp4 -vn -ac 1 -ar 48000 -c:a pcm_f32le sound.wav`, then `python3 -I sound_test.py PATH sound.wav`. Result: tones at strengths 1, 0.60 and 0.80; the film's own sound from 0:08 to 0:16 is recognized; no singer is. Output in `sound-test-result.txt`.

About 6 seconds each.
