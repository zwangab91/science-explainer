# Looking at a whole film as contact sheets

Used on the double slit, uncertainty, cat, spin, tunnelling and photoelectric films. Needs ffmpeg, Python 3 and Pillow (10.1 or newer).

Put the film at `v/NAME.mp4` and make the folders `fr/` and `sheets/`. Frames and films are not included.

- `shoot.sh`: saves one frame, named with its time. Run: `./shoot.sh NAME 86.6`
- `sheet.py`: puts the frames taken every 2.5 seconds (1.25, 3.75, 6.25 and so on) on sheets of 12 with the time on each. Run: `python3 sheet.py NAME`

Result: 564 frames across the six films, all viewed.
