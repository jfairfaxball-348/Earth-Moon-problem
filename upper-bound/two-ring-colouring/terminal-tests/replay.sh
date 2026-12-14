#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B -S verify.py
python3 -B -S sparse.py
python3 -B -S contacts.py
python3 -B -S pressure.py
python3 -B -S examples.py
python3 -B -S spheres.py
g++ -O3 -std=c++17 -Wall -Wextra completion.cpp -o completion
for n in 4 5 6 7
do
    ./completion < "tri$n.in"
done
