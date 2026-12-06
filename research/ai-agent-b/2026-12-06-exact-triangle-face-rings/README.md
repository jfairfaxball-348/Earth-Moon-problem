# Triangular face rings: one old palette covers every high-degree case

Use the same [163 old-page drawings and fixed order-38 clique-six root](../2026-12-06-exact-two-face-stars/README.md) as the one- and two-star proof. On a primary page, place a new triangle inside one simple old face. Choose three distinct boundary anchors; each triangle vertex is joined to the whole closed arc between consecutive anchors. Number the three new labels along the ordered arcs. On the other page, put three full stars in distinct old faces, an adjacent arc pair and a separate star in two distinct faces, or a second triangular ring in a simple old face. In the last case page 1 is primary and the second ring may assign any of the six label permutations. Keep duplicate contacts on page 1.

| Other-page pattern | Placements in this labelled convention | All three new degrees at least nine |
| --- | ---: | ---: |
| Three separate stars | 6,026,065,248 | 257,007 |
| Arc pair plus a separate star | 2,169,374,682 | 2,555 |
| Another triangular ring | 8,263,464 | 0 |

Each new vertex needs at least seven distinct old neighbours to survive the degree-nine filter. For two rings in old faces of sizes B and C, the three old-contact lists have total size at most B+C+6 before duplicate removal. No listed pair of old faces reaches 21. Thus no two-ring case survives.

Every high-degree case, covering **35,183** distinct ordered old-neighbourhood triples, extends the **same literal old nine-colouring**. The replay tests Hall's condition on the three sets of colours not used by old neighbours: each is nonempty, every two together have at least two colours, and all three together have at least three. The new triangle therefore receives three distinct colours. This is an exact list-colouring check, not a SAT timeout or a native UNSAT result.

If a new vertex has degree at most eight, delete it and colour it last. The two remaining triangle vertices are still adjacent on the primary page. Their two old arcs can be enlarged into the complementary closed arcs of the earlier pair construction by assigning the vacant third arc to a surviving sector. The remaining other-page stars or arcs are either separate or can be enlarged in the same way. Thus the earlier pair certificate covers the reduced graph. This justifies every low-degree case.

    python check.py receipt.json ../2026-12-06-exact-two-face-stars/certificate.json.gz

The counts and result apply to the named face constructions in the supplied rotations, not to all three-vertex extensions or to arbitrary page embeddings.
