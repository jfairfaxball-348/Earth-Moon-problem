# The 21-edge tail with four unit-deficient vertices is excluded

There is no eight-vertex-critical 15-vertex, 60-edge factor containing
a fixed K7 with exactly 21 edges on the other eight vertices, of which
four have degree eight in the full graph and four have degree seven.
This is the last unit-deficient case in the 21-edge list-tail screen;
the cases with fewer deficient vertices use the separate
[two-deficient](../2026-12-06-clean-twenty-one-two-deficient/README.md)
and [three-deficient](../2026-12-06-clean-twenty-one-three-deficient/README.md)
decks.

Fix the seven colours on K7. The four degree-seven tail vertices P
have lists of size equal to their tail degrees, and the four other
tail vertices D have lists one smaller than their tail degrees. The
tail must be connected, since a fixed K7 palette makes different
components independent and a bad component would survive deletion
outside it. A zero list on D also cannot occur in a vertex-critical
factor: it forms K8 with the fixed clique and survives any unrelated
vertex deletion. By Gallai's degree-seven forest theorem, the graph
induced on P is one of the nine four-vertex Gallai forests. D can
induce any of the eleven four-vertex graphs.

The verifier generates all connected attachments of the required
edge count, and every old list vector up to the common permutation
of the seven colours. It skips old lists already impossible on P,
because such an obstruction would survive deletion of a deficient
vertex. For any proper tentative assignment on D, at least the old
degree many colours remain at every P vertex. A connected component
of P with a larger list at even one vertex is colourable by greedy
ordering towards that vertex. Therefore blocking a component
requires equality everywhere: the D colours at the neighbours of a
P vertex must all lie in that old list and must be distinct there.
This gives exact intersection domains for the only assignments
that need to be tested for blocking.

The count of blocked proper D assignments can be compared with a
lower bound for the number using any lists of the prescribed sizes:
multiply the per-vertex lower bounds along any ordering of D, and
take the best ordering. If the count alone does not decide the
case, enumerate the lists on three D vertices. For each choice,
union the fourth colours that would complete a proper extension
among the unblocked assignments. No legal fourth list can avoid
that union. Thus every case has a proper seven-colouring or fails a
necessary vertex-criticality condition.

Run `python verify.py --out replay.json` with Python's standard library.
The replay uses no SAT package. This excludes the scoped factor, not
general 21-edge subgraphs or denser tail factors.

The checked run covers all nine residual graphs and 11,031 connected
attachment orbits. It tests 391,040 old list vectors and conducts 304
complete four-list obstruction checks after the counting filters.
None survives. The per-forest receipt and JSON are included.
