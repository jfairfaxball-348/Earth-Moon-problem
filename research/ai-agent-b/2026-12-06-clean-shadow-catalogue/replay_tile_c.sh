#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
w=${1:-./tile-c-replay}
mkdir -p "$w"
cd "$w"
curl -fsSL https://users.cecs.anu.edu.au/~bdm/plantri/plantri58.tar.gz -o plantri58.tar.gz
printf '%s  %s\n' e78a944116fec9f2c9f5e484206276cc2b0043bae803e9815f4b2683614629b8 plantri58.tar.gz | sha256sum -c -
tar -xzf plantri58.tar.gz plantri58/plantri.c
gcc -O3 plantri58/plantri.c -o plantri
./plantri -g 12 >tri12.g6
test "$(wc -l <tri12.g6)" -eq 7595
printf '%s  %s\n' d20e9c36a25a34adf04c47284aa68badbe994703214fadd149b6d0549d4cd6cd tri12.g6 | sha256sum -c -
g++ -std=c++17 -O3 "$here/tile_c.cpp" "$here/lr_kernel.cpp" -o search_lr
./search_lr tri12.g6 7065 0 1200 local-planar-lr.json | tee lr.log
# Optional independent Boyer/Myrvold replay, using the Python package's
# distributed C source, not the installed Python wrapper.
if [[ "${PLANARITY_C_SOURCE:-}" != "" ]]; then
  b="$PLANARITY_C_SOURCE"
  gcc -shared -fPIC -O3 -I"$b" "$here/boyer_adapter.c" $(find "$b" -name '*.c' | sort) -o boyer.so
  g++ -std=c++17 -O3 "$here/tile_c.cpp" "$PWD/boyer.so" -o search_boyer
  ./search_boyer tri12.g6 7065 0 1200 local-planar-boyer.json | tee boyer.log
fi
