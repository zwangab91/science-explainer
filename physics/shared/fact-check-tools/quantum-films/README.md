# Tools for looking at film frames

Used on entanglement, quantum-teleportation, quantum-eraser, quantum-computing and aharonov-bohm. They need bash and ffmpeg. Put the film at `<film folder>/v.mp4` and run them from the folder above it.

| File | What it does | Run | Result |
|---|---|---|---|
| `contact-sheets.sh` | One labelled frame every 2 seconds, 12 to a sheet | `./contact-sheets.sh entanglement 266` | Sheets in `entanglement/s/`, looked at by eye |
| `frames.sh` | Frames at chosen times in one labelled picture | `./frames.sh entanglement out 640 4 239.8 240.0 246 248` | `out.jpg`, looked at by eye |

Only the paths in `frames.sh` were changed for publication. The pictures themselves are not included.
