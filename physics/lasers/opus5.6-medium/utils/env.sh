# shared by build.sh and test.sh
export PATH="$ROOT/node-v22.24.0-linux-x64/bin:$PATH"
export CHROME="${CHROME:-$ROOT/chrome-headless-shell-linux64/chrome-headless-shell}"
export CHROME_FLAGS="${CHROME_FLAGS---font-render-hinting=none --disable-lcd-text --force-color-profile=srgb}"
PY="${PY:-$ROOT/venv/bin/python}"; [ -x "$PY" ] || PY=python3
# The people, baked once from the character files (152 MB, so not shipped)
people(){ [ -f "$ROOT/src/web/a/people.json" ] || node "$ROOT/src/web/bake.mjs"; }
