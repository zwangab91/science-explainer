#!/usr/bin/env bash
# Draws six frames and compares them with a finished film: ./test.sh "/path/to/The Repeated Prisoner's Dilemma.mp4"
set -euo pipefail
FILM="$(readlink -f "$1")"; ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; L="${FRAMES:-120,1000,1900,3180,4300,5560}"
WORK="${WORK:-$ROOT/build}" FRAMES="$L" "$ROOT/build.sh" >/dev/null
for n in ${L//,/ }; do a=$(awk "BEGIN{printf \"%.4f\",($n-.5)/24}")
  r=$(ffmpeg -hide_banner -nostats -i "${WORK:-$ROOT/build}/fr/$(printf %06d "$n").jpg" -ss "$a" -i "$FILM" -filter_complex "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[a];[1:v]trim=end_frame=1[c];[a][c]ssim" -frames:v 1 -f null - 2>&1 | grep -oE "All:[0-9.]+")
  echo "frame $n ($(awk "BEGIN{printf \"%.1f\",$n/24}") s): SSIM $r"; done
