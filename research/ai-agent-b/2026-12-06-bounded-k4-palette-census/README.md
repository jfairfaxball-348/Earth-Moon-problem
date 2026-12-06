# No full weighted K₄ subdivision can give an Earth–Moon witness

**Every biplanar full clique expansion of a K₄ subdivision
is nine-colourable.** For a contradiction, assume
it is biplanar and not nine-colourable. Each adjacent
bank sum is at most eight and every thread is
[nontrivial in terminal overlap](../2026-12-06-elastic-thread-bounds/README.md);
otherwise the remaining series–parallel quotient has a
proper nine-colouring that extends over that thread.
Thus all four branch sizes lie in 1–7, and every
thread length is below twice its smaller terminal size.

We exhaust the 210 sorted branch-size quadruples.
For each pair of branch sizes, a path dynamic program
keeps the internal weight sum and last weight. Those
are enough to recover the exact attainable interval
when the path ends. For every interval it minimizes
two **separate** geometry quantities across admissible
words: cross edge count minus four times the internal
order, and full edge count minus six times that order.
The minimizers need not be the same path; using their
minima independently is a relaxation, and cannot
discard an actual biplanar witness.

For every core cycle we require its exact palette
compatibility and its geometric cross-edge bound.
For a direct triangle its banks form a clique and
have total at most eight. For other cycles the cross
subgraph is triangle-free. We also apply the full
two-page Euler cap and, when no direct triangle is
present, the full cross-only triangle-free cap.
These constraints reduce the search to 154,812
exact four-terminal palette tests, of which 77
profiles fail with nine colours.

Each of the 77 profiles has finitely many literal
thread words. For an odd path of length 2r+1 and
nontrivial upper overlap U, r≤U. For an even path
of length 2r and nontrivial lower overlap L,
r≤min(a,b)−L. The internal weight sum is then fixed.
Enumerating all 211 word products, not only the
individual cost minimizers, gives 47 density or
cycle rejections and three repeated labelled graphs,
leaving 161 literal graphs to audit geometrically.
The remaining orders are 19, 24–26, 28, 34 and 37;
no surviving word has a thread length above five.

## Final literal geometry

Every one of the 161 graphs fails biplanarity. The
archive supplies 61 labelled certificates of the
[K₉ linking lemma](https://rstation.ai/problems/earth_moon/papers/13)
and 100 literal isomorphism maps to the certified
graphs. For each certificate, completing the missing
contacts of one outside vertex to a K₈ gives K₉;
for every missing contact the alternative identification
also gives a K₉ on a disjoint eight-clique. The replay
checks all adjacency requirements directly against
the original full expansion. No SAT timeout or
absence of a drawing is used as a negative result.

Run `python3 verify.py --out screen.json`, then
`python3 verify_geometry.py geometry-*.json.gz --screen screen.json`.
The standard-library checks regenerate all terminal
profiles and all literal edge sets, and require a
verified nonbiplanarity proof for **every** one of the
161 remaining graphs. The theorem is about the complete
bank construction. Edge edits, different quotients
and nonclique banks remain open.
