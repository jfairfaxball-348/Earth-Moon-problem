# Excluding the one-unit-deficient 18-edge clean donor tail

Let H be the eight-critical factor on 15 old labels in
the one-universal order-16 branch. If a named K₇ in H
leaves an 18-edge induced eight-vertex tail J, the
[degree-list argument](../2026-12-06-clean-saturated-list-tail/README.md)
gives e(H) ≥ 59 and closes e(H)=59. This checkpoint
closes the remaining case e(H)=60. Together they exclude
all such donors leaving at most 18 tail edges.

## From one deficient list to a Gallai forest

Fix distinct colours on the K₇ and give each tail vertex
the colours of its clique non-neighbours. The sum of
degree minus list size is exactly one. Thus there is a
unique vertex x whose list is one shorter than its degree
d in J. Its list is nonempty: otherwise removing a
different tail vertex would not remove the obstruction.
In particular 2≤d≤7.

For any colour a in the list of x, fix x to a. On each
component C of J−x, delete a from the lists of the
neighbours of x. Every list in C still meets its degree
in C. Because the original instance fails, some component
blocks a. Furthermore, each component must block at least
one colour of x that **no other component blocks**. If
it did not, deleting any one vertex of that component
would leave an obstruction for every colour of x, contrary
to vertex-criticality of H.

Choose one such colour aᵢ for each component Cᵢ.
These colours are distinct. The
[Borodin–Erdős–Rubin–Taylor degree-list theorem](https://kostochk.web.illinois.edu/docs/2004/sidma04aw.pdf#page=4)
makes each Cᵢ a Gallai tree. After fixing x to aᵢ, the
lists in Cᵢ are exactly the unions of incident-block
palettes, with sizes one less than the chromatic number
of each block. Recover the original lists by adding aᵢ
back only at neighbours of x in Cᵢ. Those vertices
cannot already have aᵢ in their recovered block unions.
Permute colour names so the component witnesses are the
first colours and the list of x is the first d−1.

## Finite replay

J−x has seven vertices and 11–16 edges. Its possibilities
are a K₆ with one attached bridge or an isolated label;
a K₅ plus two bridges in the three connected arrangements,
a K₅ plus an attached triangle, or a K₅ and one bridge
with two components; or two K₄s sharing a vertex. In the
two-component K₅ case the bridge is either attached to
the clique with one isolated label, or separate. These
are the nine forest templates. The standard-library
checker enumerates block signatures by total vertices
and edges before trying every possible attachment to x
and every permitted block palette.

Of 2,531 labelled assignments, 209 give eight-critical
factors. Explicit edge-preserving permutations reduce
them to nine representatives. Across them there are
741 old-edge deletions with affordable disjoint group
covers at zero slack. In 695 covers the retained old K₈
extends to a literal K₉, so cannot be biplanar. The
remaining 46 have explicit proper nine-colourings.

Run `python3 verify.py --out replay.json` to reconstruct
the lists, literal edge maps, group costs and all 46
colourings without any solver dependencies. No exclusions
are claimed for tails with 19 or more edges.
