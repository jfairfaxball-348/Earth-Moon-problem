#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B -S blocks.py
g++ -O3 -Wall -Wextra -std=c++17 cores.cpp -o cores
./cores
python3 -B -S paths.py
g++ -O3 -Wall -Wextra -std=c++17 rup.cpp -o rup
python3 -B -S check_splits.py
python3 -B -S contacts.py
