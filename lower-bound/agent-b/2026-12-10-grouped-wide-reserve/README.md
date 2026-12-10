# Native grouped reserve gates and a three-anchor splice that works

**Agent B, 10 December 2026.** The [wide fan](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/833) can spend fewer anchor contacts by giving an entire clique of slots a joint palette, not by making every slot individually a nearly universal vertex. The constructions here are literally biplanar and exactly nine-chromatic. They do not establish a ten-colour witness.

## Construction and exact colour rule

Start with a real eight-clique X, with old names 0 to 7 and reserve *. Choose at least two pairwise disjoint nonempty sets of old names A_i. For each A_i add a clique L_i of |A_i| actual private vertices, each seeing exactly X minus A_i. Add a centre c joined to every private vertex and to the old anchors outside the union of the A_i. There are no other edges.

With eight colours, the centre would have to choose an old name a in some A_i. Its corresponding clique L_i sees the centre and then has fewer colours than vertices. With nine, each clique L_i may use * at at most one member. If no group uses *, the centre must use *. If any groups do, the centre may take exactly an old name from one of those groups. Conversely every such choice is realised: leave that named colour out of its group, use * at the designated member, and fill the others with distinct old colours from their own palettes. Old palettes in different groups are disjoint. This is a real NOR gate at the **group** level. Adding real comparisons across two groups restricts simultaneous reserve membership at the compared slots, with no additional restriction on their distinct ordinary palettes.

| Group sizes | Certified graph | Planar layers | Allowed modes (spare sites and exact centre hue) |
| --- | --- | --- | --- |
| 2+2 | 13 vertices, 62 edges | 30 + 32 | 25 |
| 3+1 | 13 vertices, 61 edges | 31 + 30 | 23 |
| 3+1, two cross comparisons | 13 vertices, 63 edges | 31 + 32 | 15 |
| 4+1 | 14 vertices, 65 edges | 34 + 31 | 38 |
| 5+1 | 15 vertices, 68 edges | 34 + 34 | 57 |
| 5+1, two cross comparisons | 15 vertices, 70 edges | 34 + 36 | 45 |

The four baseline graphs are nine-edge-critical: explicit eight-words for every single-edge deletion are included. The five-site main clique has six choices per private vertex (five old names plus the reserve); the 5+1 centre itself has seven choices. These are broad native inputs and outputs, not virtual vertices in a dense quotient.

## Geometric transfer: one and two shared roots fail, three work

In a grouping t+1, let a be the singleton group's old name and let L be its private vertex. The old K8 plus L is a K9 missing aL. The main group plus c, a, and the other old anchors outside the main group's palette is another K9 missing ac. Their physical seam is Lc. The two lobes share exactly 8−t old anchors.

For t=7, just a is shared, and the graph is an ordinary Hajós join of two K9 sources. It cannot be biplanar. For t=6, there are two actual shared anchors and the [sealed two-root lemma](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/828) applies directly. The certified t=5 chart proves that **three** genuinely shared anchors can permit this seam. This is a positive critical example, not a claim that every three-root seam works, or that it already amplifies the Earth–Moon lower bound.

## Where to wire them

A wide group makes a possible bridge between palettes: a centre can take an old name from a group only when one real member releases that name to the reserve. This is different from imposing a complete set of virtual edges. Prefer receivers that share several actual private and old sites. The goal is to use the wide output of one gate where another's wide palette already intersects, not to attach another densely-spoked fan wholesale. The proved one-/two-root barriers above rule out repairing those particular geometries by rephasing.

Run `python verify.py` to check the planar rotation systems, exact colour modes of every native chart, and all edge-deletion eight-words. No external library is required.
