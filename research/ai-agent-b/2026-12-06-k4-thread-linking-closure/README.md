# Linking closes the two remaining unedited K₄-thread graphs

The [15-graph exact-ten portfolio](../2026-12-06-k4-thread-portfolio/README.md)
left the split tests on two abstract ten-colour graphs,
of orders 28 and 37, open. Both are **not biplanar**:
this checkpoint verifies literal instances of the
[K₉ linking lemma, rStation Paper 13, Lemma 1](https://rstation.ai/problems/earth_moon/papers/13).
Thus every unedited graph in that portfolio is now
geometrically excluded. Edited derivatives are a
separate question.

For each certificate, an outside vertex a and an
eight-clique Y would make K₉ if the missing a–Y edges
were supplied. For every missing contact c, the
certificate gives a separate eight-clique outside
Y∪{a}. Every vertex of that clique is adjacent to a
or to c in the recorded edge subset. Identifying a and c
in the graph for the relevant branch of the linking
lemma would again give a literal K₉. The lemma only
contracts connected sets within one layer; it does not
assume biplanarity is minor-closed.

Ten distinct certified edge subsets are given on the
28-label graph and 25 on the 37-label graph. Any
biplanar edge edit of either graph must hit every one
of its certified subsets, even if other edges are
inserted. The standalone replay checks the literal
edges and the elementary deletion floor for each deck.

The chromatic status of the two unedited graphs was
also independently replayed with an ordinary nine-colour
CNF and external DRAT checker, using a literal K₈ only
to fix eight colour names. The CNF fingerprints are
recorded below for reproducibility. None of this
constitutes a ten-colour biplanar witness.

Run `python3 verify.py evidence.json.gz`.

| Labels / edges | Variables / clauses | SHA-256 of independently verified non-nine CNF |
|---:|---:|---|
| 28 / 148 | 252 / 2376 | `e39b31e66783577182d437409dde3b5ae41c442355f6a7e1a129953e7762b0db` |
| 37 / 204 | 333 / 3213 | `b73c9f7d9f373a43cbab6542b3ebf1cc9d063da9385a6cea2cba26f011043797` |
