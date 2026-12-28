# Independent first-pass audit and replay of Theorem 16 (28 Dec 2026)

Status: **partial audit, controls reproduced, not a full independent mathematical review or full exhaustive replay.** The no-low-K8 theorem remains an important dependency of the new notes in this directory.

## Reproduction

Cloud Linux, Python 3.12.16, NetworkX 3.7, python-sat 1.9.dev28, g++; CaDiCaL release 1.7.4 built from its public source at commit a9305c2f58e46b7f39fed4e9cf63d61d0dae7ef7. Pulled only the relevant files from main (the repository is large). Git blob hashes confirmed:
- check_k8.cpp: 5999f938cef58546497e26188c4c55e74c9d914a
- search_k8.cpp: 50f1243413a8067ad10c603495be3af962c3917f
- tools/native/earth_moon_planar.cpp: 0b415e37fb667a8085245fca6bc5d79d5c8b14cb
- placements.txt.gz: 25a198dee32dc98981ba45e860c8a13ac5c3936b
- drawings.py: 351d1afbca7a5f9d296083ef75f5a92924a66ef9
- second_check.py: 765507eaade616f005968d4a3786277cc446c00d

The second-checker's true-placement control accepted **300/300**. Rebuilt and ran both original C++ programs with CaDiCaL 1.7.4; the primary checker also accepted **300/300** true placements. Regenerated drawings from scratch: 1403 complementary splits, 63408 drawing pairs before quotient, 27560 classes; exact MD5 **e6e7b1f03147f9cdc097e5c05a4da0f9**, matching the repository's expected list.

Replayed 30 sample drawings: all 30 refuted, **155030 reductions verified and 1512891 LRAT steps checked**. Drawing 26347 (the only recorded drawing needing F15/F16) was included, with the -f option. Independently reran its 2990 generated reduction records in second_check.py, which reported all checked and the drawing refuted, exit 0, 115 seconds. Record Git hash fe10f95c36e6e2b3fac68f2dacf2aaefd3227689 (468472 bytes); generated records are reproducible rather than committed in bulk. The exact commands/settings match the repository sample using 6 workers, time limit 180 processor seconds per drawing.

For a standard checked-out repo with the documented libraries:
```sh
cd upper-bound/high-degree/no-low-k8
python3 drawings.py > drawings.txt
md5sum drawings.txt
python3 run_k8.py control
python3 second_check.py -t placements.txt.gz
g++ -O2 -std=c++17 search_k8.cpp -o search_k8 -lcadical
g++ -O2 -std=c++17 check_k8.cpp -o check_k8 -lcadical
printf '26347\n' | ./search_k8 drawings.txt -t 180 -f > 26347.records
./check_k8 drawings.txt < 26347.records
python3 second_check.py drawings.txt < 26347.records
```

Sample stdout (C++ checker):
```
400 ok reductions 8372 variables 3753 clauses 31373 steps 92143 time 2.460 0.055 2.118
1350 ok reductions 999 variables 3784 clauses 24376 steps 2533 time 0.081 0.036 0.008
2300 ok reductions 5500 variables 3941 clauses 30271 steps 52094 time 1.186 0.050 0.788
3250 ok reductions 1977 variables 3865 clauses 25855 steps 40271 time 1.110 0.016 0.949
4200 ok reductions 8504 variables 3866 clauses 32382 steps 100992 time 4.942 0.046 2.472
5150 ok reductions 35736 variables 3943 clauses 60512 steps 288362 time 41.218 0.140 8.408
6100 ok reductions 2368 variables 3886 clauses 26574 steps 9802 time 1.229 0.024 0.358
7050 ok reductions 1202 variables 3843 clauses 24828 steps 29224 time 0.851 0.017 0.719
8000 ok reductions 3414 variables 3853 clauses 27070 steps 46398 time 1.708 0.040 1.499
8950 ok reductions 1762 variables 3745 clauses 24547 steps 6395 time 0.148 0.012 0.053
9900 ok reductions 7907 variables 3742 clauses 30595 steps 105734 time 2.708 0.023 1.862
10850 ok reductions 1154 variables 3724 clauses 23600 steps 6198 time 0.218 0.065 0.148
11800 ok reductions 420 variables 3886 clauses 24570 steps 1452 time 0.021 0.018 0.023
12750 ok reductions 4578 variables 3946 clauses 29355 steps 50891 time 1.003 0.045 0.854
13700 ok reductions 2257 variables 3800 clauses 25459 steps 9884 time 0.815 0.068 0.458
14650 ok reductions 17948 variables 3945 clauses 42715 steps 194048 time 8.297 0.097 6.098
15600 ok reductions 726 variables 3863 clauses 24624 steps 5016 time 0.241 0.031 0.126
16550 ok reductions 13160 variables 3946 clauses 38325 steps 101115 time 4.669 0.116 2.694
17500 ok reductions 12188 variables 3910 clauses 36690 steps 126236 time 6.232 0.075 3.781
18450 ok reductions 1905 variables 3912 clauses 26409 steps 7280 time 0.218 0.027 0.143
19400 ok reductions 6857 variables 4024 clauses 33414 steps 51445 time 2.746 0.025 1.742
20350 ok reductions 3299 variables 3889 clauses 27470 steps 59990 time 3.176 0.051 2.490
21300 ok reductions 994 variables 3737 clauses 23677 steps 6817 time 0.120 0.020 0.128
22250 ok reductions 1613 variables 3729 clauses 24211 steps 7635 time 0.441 0.017 0.110
23200 ok reductions 1529 variables 3921 clauses 26274 steps 42344 time 0.910 0.021 0.801
24150 ok reductions 1429 variables 3877 clauses 25565 steps 6825 time 0.208 0.016 0.087
25100 ok reductions 1818 variables 3895 clauses 26320 steps 36479 time 0.564 0.026 0.666
26050 ok reductions 1530 variables 3960 clauses 27003 steps 9554 time 0.277 0.020 0.157
26347 ok reductions 2990 variables 3798 clauses 25378 steps 12653 time 0.471 0.015 0.116 with F15 and F16
27000 ok reductions 894 variables 3925 clauses 26331 steps 3081 time 0.217 0.020 0.024
```

## First-pass mathematical review (not certification)

- Lemma 1: complements of the forbidden sets, Hall's condition, and P(q)≤5 imply the only possible deficient subsets have size 7 or 8. The two bad types correctly follow.
- Lemma 2: take an extremal union on fewest vertices and most edges, triangulate both layers, and minimize the number of doubled Q-edges. Adding a non-Q missing edge while preserving all other non-Q edges of a layer would reduce its Q-edge count, and the complement layer covers all removed doubled Q-edges. Sound first-pass reasoning.
- Lemma 3(a,b): disconnected components can be attached with a missing edge having an outside end, contradiction; cofacial outside vertex and other vertex can be joined, forcing adjacency. Part (c), fan faces, and the reflection/retriangulation steps of Lemmas 4–6 need a stricter topological review, in particular where face boundary walks repeat vertices and have multiple components.
- Drawings generator inspected: isomorphism quotient on planar graphs built up one edge at a time, complementary split check, all face/corner placements per edge with all partitions of unrelated boundary components, followed by automorphism and equal-layer exchange quotient. Regenerated exact expected hash. Need a formal completeness justification for discarding orientations of individual boundary walks and for arbitrary embedding choices (the stated rules only use unoriented boundary orders). The independent list code has not been recreated in this session.
- Review Rule 4 C++ logic: type b permits one wasted colour among the named neighbours and collapses all colours outside D to one abstract label (ignores chord inequality within that label, which relaxes rather than restricts possibilities). Type a treats names with no known nonexceptional Q-neighbour as unconstrained, likewise a relaxation. No specific flaw established; audit name distinctness and the Rule 1→Rule 4 bridge carefully before trusting every clause.
- C++ Rule 3 model: wheels force boundary cyclic order, and disjoint-set incidence graph checks acyclicity for all possible free-region placements, including bare-region grouping. Inspect its termination/coverage and the geometric gluing proof; the combinatorial planarity check alone is not the geometric proof.
- Refuter reads original clauses and validates reverse unit propagation for every asserted clause up to a derived empty clause. Reproduced over 1.5M steps in the sample; this is not by itself assurance of the facts or reductions' correctness.
- F16 is argument-specific to one drawing; both checkers reproduced that drawing, but both depend on the stated geometric F16 proof. Review separately: the five y-s-z paths, existence of intermediate outside vertex, adjacent-face square chain, and ability to draw both the new chords and link together.

Next audit: finish rigorous Lemmas 3–6/F7/F8/F14/F16; compare actual encodings of F1–F16 to statements, not only true-placement controls. Do not label Theorem 16 independently verified merely because samples pass. The entire 27,560 drawing refutation was not replayed.
