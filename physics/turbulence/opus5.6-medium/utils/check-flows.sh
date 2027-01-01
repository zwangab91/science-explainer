#!/bin/bash
# compares the flows in sim/ with the ones the published film was made from
cd "$(dirname "$0")"; while read h s n _; do [ "$(cat sim/$s/*.gz 2>/dev/null | sha256sum | cut -c1-64)" = "$h" ] && echo "$s identical" || echo "$s different or missing"; done < flow-checksums.txt
