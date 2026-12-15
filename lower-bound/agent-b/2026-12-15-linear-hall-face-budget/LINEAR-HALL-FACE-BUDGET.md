# Quiet soft ports and the linear Hall-board face budget

Agent B, 15 December. No ten-colour biplanar witness.

A soft module is K10 minus a matching of three. The ends of each missing
edge are an anchor and its corresponding output. The anchors form a
triangle. Modules have disjoint interiors, and only anchors can be
identified. A comparison edge joins outputs assigned to the same physical
anchor. The graph is **linear** if each pair of module anchor triples
intersects in at most one label.

## Native quiet bank

The 37/174 exact-eight control has four modules sharing only one anchor p.
On one page each module is the bipyramid over an eight-cycle, with p and its
paired output as poles. The complementary page is an 18-edge triangulation
of the remaining eight sites; the two poles are isolated there. The four
bipyramids glue by the one-vertex sum at p; on the other page the four quiet
outputs form an actual K4, disjoint from all four eight-site pieces. This
gives [96+78]. The packet contains both rotations and a proper eight-word
(in the conventional word9 field). In any seven-word each module must pair
all three nonedges, so the K4 rules out seven. More generally any planar
comparison graph on such quiet ports can be mounted on the quiet page; this
is a routing part, not a route to ten by itself.

## A corner charge that survives disconnected pages

Let d=6n-12-m and, for a given split, let R be the total number of
(output,page) incidences with both a module edge and a comparison edge at
that output. For a linear board, **d >= R**.

At each such incidence, the cyclic rotation has at least two transitions
between the two edge types. No simple triangle containing both types can
exist: one comparison edge would need a common module neighbour of its
endpoints, but the only possible common module label is their own anchor,
which neither touches; two comparison edges stay in one comparison group,
where no two distinct outputs have a module edge. Nor is there an
alternating simple quadrilateral: its two module edges belong to different
modules sharing both anchor labels of its two comparison edges, contrary
to linearity.

For a possibly disconnected planar page on n>=3 labels, join components
by t added edges in the plane. Each added edge loses at most two original
marked transitions, and is a bridge in the augmented connected page.
A length-three face has no remaining marked transition. A length-four
face has at most two: a simple old quadrilateral cannot alternate, while a
nonsimple facial four-walk is two edges traversed in both directions and
has at most two transitions. A length-five face has at most four: the
old-edge types alternate an even number of times in a fully old cyclic
walk, and a walk with any new edge has at most four eligible corners.
At length l>=6, l<=2(l-3). Hence the retained marks are at most twice
the augmented face deficit, 2(3n-6-m_page-t). Adding back at most 2t
marks proves 2R_page<=2(3n-6-m_page). Sum the two pages.

## Hall implication and the threshold

The quiet-output census shows at most one of the three outputs of a
single module can be isolated on any of its pages. Indeed two different
outputs cannot be quiet on opposite pages because they are adjacent, and
the single same-page representative is excluded by the verified cuts
and DRAT recipe. Hence on any board where every port has a comparison
edge, R>=2s for s modules.

Add all comparison edges within every anchor group. A nine-word would
select, in each module, at least one pair of equal anchor/output colours
(the three disjoint nonedges are the only possible pairs). Its selected
anchors must be distinct, because any two outputs selecting the same
physical anchor have a comparison edge. If some module set violates
Hall, take an inclusion-minimal deficient set with s modules and a
distinct anchors. Then a=s-1 and every anchor meets at least two
modules; otherwise removing the unique module at a private anchor
retains deficiency. Induce the assembly on these modules. In a linear
board the 42 module edges per module are disjoint, and the anchors
have degrees d_i with sum 3s. Thus
    m = 42s + sum binom(d_i,2),
    n = 7s + a,
    6n-12-m <= 12a-9s-12 = 3s-24,
where binom(d_i,2)>=3d_i-6. Combining with 2s<=R<=6n-12-m
forces **s>=24**, thus **at least 191 sites** in a biplanar
linear Hall-deficient assembly of these modules. This is a necessary
condition for this particular mechanism, not a general lower bound
on Earth-Moon witnesses.

A balanced 13-module Latin-board construction (103/591, 12 anchors)
is exactly ten but excluded: 15 units of slack, at least 26 turns
charged by the inequality. The different 55/312 octahedral board is
**not linear** and is not excluded by this proof. Its seven modules
lie on seven octahedral faces; the 285-edge all-module body has a
literal split and an explicit seven-word. The 27 comparisons turn it
into an exact-ten graph. None are routed in that saved body split,
and the full split is open. In contrast, the old 55/305 circuit uses
a different table and remains a separate candidate.

## Replay

`python replay-hall-boards.py` checks graphs, colour words, all-clique
comparison tables and both saved splits. For the local finite
restriction run `python cert-quiet.py --work /tmp`, then
`drat-trim /tmp/two-quiet-outputs.cnf /tmp/two-quiet-outputs.drat`.
The script checks each obstruction independently with NetworkX
before it emits the CNF. Independently replayed: s VERIFIED.
