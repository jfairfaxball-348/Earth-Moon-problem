#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B -S arithmetic.py
python3 -B -S terminals.py
