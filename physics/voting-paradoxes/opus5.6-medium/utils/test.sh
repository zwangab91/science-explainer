#!/bin/bash
# Draws six frames and compares them with a film file:  bash test.sh "Voting Paradoxes.mp4"
cd "$(dirname "$0")"; [ -d venv ] && . venv/bin/activate; PREP_ONLY=1 bash build.sh >/dev/null; python3 src/compare.py "$1"
