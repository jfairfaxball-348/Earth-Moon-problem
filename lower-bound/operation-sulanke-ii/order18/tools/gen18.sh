#!/bin/bash
# gen18.sh NAUTY_DIR OUT.g6 -- regenerate the order-18 candidate list (ORDER18.md §3).
#
# NAUTY_DIR holds nauty 2.8.8 binaries geng and labelg.  Builds mtfgen and
# mtffilter with cc, runs Lemma Q for d = 8 (Q on 9 vertices) and d = 7 (Q on
# 10 vertices), canonically labels, and writes the sorted isomorphism classes.
# Expected: 7755 lines, sha256 f276501ca3e8ec478523a6ea147a0dbc39ea56800d60a448ee5ea5df37e3f430.
set -euo pipefail
NA=$1; OUT=$2
HERE=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
cc -O2 -o "$T/mtfgen" "$HERE/mtfgen.c"
: > "$T/raw"
for d in 8 7; do
  r=$((17 - d))
  "$NA/geng" -tq -D$((d - 1)) $r | "$T/mtfgen" 18 $d 8 57 72 >> "$T/raw"
done
"$NA/labelg" -q < "$T/raw" | LC_ALL=C sort -u > "$OUT"
wc -l < "$OUT"
sha256sum "$OUT"
rm -rf "$T"
