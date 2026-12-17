#!/bin/sh
# Work in a disposable copy. Original replay scripts write generated inputs and binaries.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM
cp -R . "$tmp/notes"
cd "$tmp/notes"
export PYTHONDONTWRITEBYTECODE=1
for dir in */; do
    if test -f "$dir/SHA256SUMS"; then
        (cd "$dir" && sha256sum -c SHA256SUMS >/dev/null)
    fi
done
python3 -B -S earth_moon_12_to_6.py
(
    cd reverse
    python3 -B -S verify.py
    python3 -B -S verify.py overlap.json
    python3 -B -S local_proof.py
)
for dir in terminal-tests two-pairs three-matches through-26; do
    echo "Replaying $dir"
    (cd "$dir" && sh replay.sh > actual.log 2>&1) || { tail -n 20 "$dir/actual.log"; exit 1; }
    diff -u "$dir/replay.log" "$dir/actual.log"
done
for dir in twelve/first twelve all-orders moving-vertex slides through-99 through-100 critical-cuts nonspanning deficit overlap interfaces; do
    echo "Replaying $dir"
    (cd "$dir" && python3 -B -S verify.py >actual.log && diff -u checks.txt actual.log)
done
(cd through-99 && python3 -B -S cycles.py >actual-cycles.log && diff -u cycles.txt actual-cycles.log)
(cd overlap && python3 -B -S crosscheck.py >actual-crosscheck.log && diff -u crosscheck.txt actual-crosscheck.log)
(cd interfaces && python3 -B -S orders.py >actual-orders.log && diff -u orders.txt actual-orders.log)
(cd interfaces && python3 -B -S crosscheck.py >actual-crosscheck.log && diff -u crosscheck.txt actual-crosscheck.log)
echo 'All finite checks passed.'
