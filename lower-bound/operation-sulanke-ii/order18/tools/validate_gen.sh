#!/bin/bash
# validate_gen.sh NAUTY_DIR n D amax emin emax
# Compare Lemma-Q generation (mtfgen, all d <= D) with the direct definition
# (geng -t | mtffilter) on n vertices: maximal triangle-free, Delta <= D,
# alpha <= amax, emin <= e <= emax.  Prints both class counts and the diff size.
# The star K_{1,n-1} is not produced by mtfgen (its d = n-1 leaves Q empty).
set -euo pipefail
NA=$1; n=$2; D=$3; A=$4; m=$5; M=$6
HERE=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
cc -O2 -o "$T/mtfgen" "$HERE/mtfgen.c"
cc -O2 -o "$T/mtffilter" "$HERE/mtffilter.c"
"$NA/geng" -tq -D$D $n $m:$M | "$T/mtffilter" $D $A $m $M 2>/dev/null | "$NA/labelg" -q | LC_ALL=C sort > "$T/a"
: > "$T/raw"
for d in $(seq 1 $D); do
  r=$((n - 1 - d)); [ $r -ge 1 ] || continue
  "$NA/geng" -tq -D$((d - 1)) $r | "$T/mtfgen" $n $d $A $m $M 2>/dev/null >> "$T/raw"
done
"$NA/labelg" -q < "$T/raw" | LC_ALL=C sort -u > "$T/b"
echo "n=$n D=$D alpha<=$A e=$m:$M direct=$(wc -l < "$T/a") mtfgen=$(wc -l < "$T/b") diff=$(diff "$T/a" "$T/b" | wc -l)"
rm -rf "$T"
