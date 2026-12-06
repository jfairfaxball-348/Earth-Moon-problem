# A finite normal form for eight-critical factors with two disjoint K7s

The [one-universal, order-16 branch](../2026-12-06-two-universal-order16-shadow/README.md)
allows an eight-vertex-critical factor H on 15 vertices with
55–60 edges. If H contains two disjoint K₇s, it suffices to
test **eleven labelled factor templates up to transposing the
two named cliques**. This is a donor reduction, not a proof
that every resulting clean lift is nonbiplanar.

## Normal-form proof

Name the cliques A and B and the remaining vertex c. Keep
the two cliques while deleting other edges as long as eight
colours are still required. The resulting spanning factor is
still vertex-critical: removing any vertex leaves a subgraph
of the corresponding seven-colourable deletion from H. In
particular c still has degree at least seven and the factor
still has at least 55 edges by the critical edge bound used
in the order-16 reduction. This bound also applies to a
vertex-critical graph by passing to a spanning edge-minimal
one. Its clean shadow lift using any fixed permitted groups
is a subgraph of the original lift. Clear the same old edge
if still present, or any remaining old edge if it was already
deleted; independence is preserved and all shadow
neighbourhoods can only shrink.

Seven colours on A ∪ B correspond to a perfect matching
of the bipartite graph of cross nonedges. Fix one such
matching, which exists by deleting c. Make each matched
pair a label, and add a directed arc i → j for each cross
nonedge from Aᵢ to Bⱼ. An arc lies in some perfect matching
exactly when its endpoints lie in the same strongly
connected component: the symmetric difference with the
fixed matching consists of directed cycles, and conversely
one can flip a directed cycle. Call a cross pair *admissible
for c* if both endpoints miss c. A perfect matching containing
such a pair would use only seven colours on the whole factor.

Every cross edge of the factor is deletion-critical by
construction. Inserting its arc must therefore produce
a perfect matching containing that new arc, since a
seven-colouring not using the new arc would already work.
Between incomparable components this is impossible for
either direction, so the component order is total. Every
forward arc between distinct components must already be
present; inserting a missing forward arc cannot form a
cycle. All backward arcs are absent by definition.
Within one component all admissible-for-c arcs must be
absent. Conversely, adding a missing inadmissible arc
within a component changes no component and cannot make
an admissible-for-c pair matchable. Thus these are all
the missing arcs within components.

Consequently a shape is determined by its ordered
component sizes sᵢ (summing to seven) and counts aᵢ,bᵢ
of non-neighbours of c on each side in each component.
The factor has

    m = 56 + Σ(i>j) sᵢsⱼ + Σᵢ (aᵢbᵢ − aᵢ − bᵢ)

edges. The cross block cost Σ(i>j) sᵢsⱼ is at most eleven,
because A and B use 42 edges and c uses at least seven.
A matching inside component i requires aᵢ+bᵢ ≤ sᵢ.
If c has a neighbour on one side of a component, it must
have a non-neighbour on the other side, or deletion of
that incident edge could not extend any matching over c.

## Replay and limits

Run `python3 verify.py --out factors.json`. The standalone
standard-library checker enumerates the bounded descriptors,
computes actual matching components, and checks that the
factor is not 7-colourable while each vertex deletion and
each allowed edge deletion is 7-colourable. It fixes the
colours of a surviving K₇ and checks all remaining lists
by exact search. The induced K₇s themselves are preserved
rather than having their edge deletions tested. Transposing
the two named cliques reverses the component order and
exchanges the hole counts.

The 99 surviving input descriptors yield 19 ordered
minimal descriptors, or 11 after this transpose rule.
Eight templates have 55–57 edges and three have 58–59.
No minimal clique-preserving template has 60 edges.
The 11 are a covering list, not a claim of 11 ordinary
unlabelled graph-isomorphism classes. Factors without two
disjoint K₇s, and the geometric dispositions of their clean
lifts, are not covered.
