# Solver replay instructions

Linux, Python 3, NetworkX, Boost Graph headers, g++, and libz3.so.4. Run replay.py and compile oracle.cpp as in README.md. Z3 is called through its C API, no Python binding needed. These are bounded heuristic/exact-relaxation searches, not independently proof-logged UNSAT claims. Recheck every candidate with NetworkX and its rotations.

```sh
python lazy.py 6 20 local 8
python lazy_static.py 2 30 local 10
python lazy_fast.py 6 12 local 12
python multi.py 6 12 local 12
python covered.py -1 345 all 12
python covered.py 2 345 all 12
python covered.py 6 345 all 12
python lns.py 2 12 12 fixed
python lns.py 2 12 12 free
```

The first five scripts take missing-edge index, transfer budget, scope (local/all), seconds. Covered index -1 means full 345-edge target; use budget 345 and all. Optional-edge LNS takes donor module index (0=10..26,1=27..43,2=44..60; -1=all), incumbent assignment changes allowed, seconds, frame fixed/free. All timed model counts depend on platform. Solver calls have their own time cap, so wall times are approximate. A local frame-only solver UNSAT is scoped to its fixed exterior and Hamming radius and is not a proof of nonbiplanarity. Multi collects additional witnesses by deleting one movable obstruction edge temporarily, not by deleting edges from the final target. All added cuts apply to the actual candidate edge subsets.

For future use combine optional-edge LNS with guarded all-length separation on the full target: activate a separation constraint only if all edges in its K9-e or covered K8 premise are present (choose one present spoke per clique vertex if there are two alternatives). Do not apply full-target premises unconditionally to partial drawings. No improvement over 336 is reported.
