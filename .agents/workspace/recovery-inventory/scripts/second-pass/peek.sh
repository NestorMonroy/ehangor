#!/bin/bash
# peek.sh DIR [lines]: muestra cabeceras de archivos no versionados del escaneo
n=${2:-4}
awk -F'\t' -v d="$1" '$1==d && $6=="0" && $7=="0"{print $2}' /tmp/kr2-work/scan.tsv | while read -r f; do
  if file -b --mime "$f" | grep -q text; then echo "=== ${f#/tmp/} ($(stat -c %s "$f"))"; head -n $n "$f" | cut -c1-200; else echo "=== ${f#/tmp/} BINARY $(stat -c %s "$f")"; fi
done
