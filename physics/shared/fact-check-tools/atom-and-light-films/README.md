# Frame tools for the atom and light films

Used on lasers, atomic spectra, blackbody radiation, gold foil, Pauli exclusion, the atom film, the electron film and the Bose–Einstein condensate film.

| File | What it does | Run |
|---|---|---|
| `frames.sh` | Saves a frame every 2 seconds, stamped with its time | `sh frames.sh <name>` (reads `v/<name>.mp4`, writes `f/<name>/`) |
| `contact_sheets.py` | Puts every second frame on sheets of nine | `python3 contact_sheets.py <name> ...` (needs Pillow and an existing folder `sh/`) |

**No longer available:** the calculations for lasers, atomic spectra, blackbody radiation, gold foil, the atom film and the electron film. They were typed into the shell and not saved. Their results are in the reports.
