# Necessary support conditions for two new vertices

All ten labelled old roots in the [saturated-cut roster](../2026-12-06-saturated-two-terminal-cuts/README.md) have 21 verified singleton ninth-colour palettes: for each old vertex b the palette gives colour nine to b alone. All ten have a two-vertex cut and a nonbiplanar universal cone, with no restriction on page reassignment.

**One added vertex.** Any biplanar extension with the old graph induced is nine-colourable. A nonuniversal addition omits an old vertex b and can take its singleton colour. A universal addition is ruled out by the cone obstruction.

**Two added vertices.** Suppose a biplanar extension has an induced old root, and is not nine-colourable. Write A and B for the respective old neighbourhoods of the two new vertices. Neither support is universal, because that cone is already excluded as a subgraph. The entire graph cannot saturate the two-page Euler bound: removing the two new vertices and the old two-vertex cut gives a four-vertex separator, while two edge-disjoint spanning triangulations force five-connectivity. Accordingly, the contact total |A|+|B| is at most 26 when the new vertices are nonadjacent, and at most 25 when they are adjacent.

- **Nonadjacent:** each support has at least nine vertices, and A∪B is all old vertices. If a support has at most eight vertices, its new vertex always has a colour left; use a singleton palette for an omission of the other vertex. If both omit b, both can take the singleton colour at b.
- **Adjacent:** each support has at least eight vertices. Otherwise the smaller support always leaves two colours; use a singleton palette for an omission of the other vertex and give them different colours. Also, if A has at most eight vertices, then A⊆B (and symmetrically). If there were b∈A−B, the singleton palette at b would give its colour to the new vertex with support B. The new vertex with support A has a colour left because it has at most eight contacts, and cannot take that singleton colour because it sees b.
- **Identical adjacent supports A=B=S:** the old graph must use at least eight distinct colours on S in every proper nine-colour palette. In particular |S−I|≥7 for every old independent set I. If I is empty and the support has at most six vertices, extension is immediate. Otherwise, if at most six support vertices lie outside I, choose a singleton palette at one vertex of I; recolour all of I to that same singleton colour. Then S sees at most seven colours and the two new vertices can take two different remaining colours.

These are necessary filters for the two-vertex case, not an exclusion of all such additions. They require the old root to be induced; extra old chords can invalidate its palettes.

Run python verify.py to check all 210 explicit singleton witnesses.
