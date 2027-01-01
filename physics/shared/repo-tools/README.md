# Scripts that build and check this repository

Published as a record. They ran on the cloud machine where the films' files were collected, so the paths in them need changing before they run elsewhere, and private details (names, message ids, private links) are replaced by words in capitals.

| Script | What it does |
|---|---|
| fetch.sh | collects a finished film: unpacks its code, makes the still and contact sheet, uploads the video |
| media.sh | still, contact sheet, length and checksum of a film |
| rebuild.sh, extra.py | check a film's rebuild package for private details and upload it |
| reword.py | sorts the untested and the missing items in BUILD.md under separate headings |
| add.py | registers a new film: its title, instructions and the maker's replies |
| build.py | writes a film's folder: research, prompts, script, film page, fact-check, code |
| reviews.py | adds the reviews and planning papers of the two Twin Paradox films |
| top.py, shared.py | write the front page and the shared pages |
| publish.sh, pushall.sh | check for private details and broken links, commit and push |
| put.py | uploads films through one-time addresses opened by [open_film_uploads.py](../utils/open_film_uploads.py), and compares checksums |
