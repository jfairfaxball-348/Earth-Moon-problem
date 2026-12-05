# Clique-bank families ruled out

Replace each vertex of a simple *quotient* graph by a nonempty clique bank, and replace each quotient edge by all edges between the two banks. This checkpoint concerns that **direct complete-join construction** only.

- Every biplanar expansion of a two-terminal series-parallel quotient, and of clique sums of such blocks, admits nine colours.
- Every biplanar expansion of a single subdivision of K4 admits nine colours, for every bank size. This second result uses exhaustive finite checking.
- Partial joins, arbitrary three-connected quotients, and gluing along non-clique interfaces are not covered.

See [the argument](argument.md) for the odd-cycle, path-overlap, and finite reductions, including the published linking lemma used for literal nonbiplanarity. There is no claimed Earth–Moon witness.

## Reproduce the finite check

Requires Python 3.10 or newer and a C++17 compiler. The replay has no third-party Python dependencies. Run from this directory:

```sh
g++ -O3 -std=c++17 k4_colour_multisets.cpp -o k4_colour_multisets
python3 verify.py evidence --seconds 300
```

The program writes `evidence/wide-replay.json`. A completed replay reports `state: verified`. It independently generates attainable palette patterns, propagates actual palette sets through paths, brute-forces selection of internal clique banks for the hereditary density gate, and checks each final literal obstruction against the graph it certifies. A replay that runs out of time reports `budget`, not an exclusion.

The labelled obstruction files retain all 70 final graphs: two have a literal K9 and 68 have checked K9 linking certificates. There are 210 branch-size multisets and 535,234 overlap/directness profiles. Of these, 480,188 admit nine colours. Of the others, 6,018 have a direct K9 and 48,982 fail a relaxed hereditary planar budget. The remaining 46 profiles give 139 literal thread choices; 69 fail the literal density budget and the final 70 are covered by the obstruction files.
