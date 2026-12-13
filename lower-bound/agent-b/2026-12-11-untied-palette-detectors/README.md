# Untied comparison of two edge or triangle palettes

An old palette here is the **set** of colours on an actual old clique. Unlike the previous wheel, no shared coloured anchors are required. One can compare two actual old edges, two triangles, or two four-cliques; all vertices and rotations in these charts are literal.

## Unordered palette inequality and cross export

Let (kin\{6,7,8\}), (p=10-k). Take two disjoint old (K_p) inputs (P,Q), and a private (K_k) divided into two nonempty groups (X,Y). Every vertex of (X) sees all (p) vertices of (P); every vertex of (Y) sees all (p) vertices of (Q). No private vertex needs to see both input cliques.

For a proper ordinary nine-colouring of the old graph, the lists in (X,Y) are the complements of the two input palettes, both of size (k-1). Hall's condition can fail only on the full (k) private vertices, and fails exactly when the palettes are equal. Thus the relation is exact in both directions. This palette inequality is weaker than forcing any particular pair of input sites to differ, and does not give an unrestricted geometric gluing rule.

If the palettes differ in (d) colours each, the private clique has exactly (k-1-d) common-list colours available. At least **(d+1)** clique vertices must therefore take a colour available to their group alone. When (d=1), **both** exclusive colours must occur, one in each distinct private group, and the two colours cross: (Q\setminus P) appears in (X), (P\setminus Q) in (Y). Every one of the other (k-2) private sites then uses one of the common-list colours. For (k=8,p=2,d=1), the only hue absent from the literal (K_8) is the input pairs' shared hue.

The standard added edge charge is (inom{k}{2}+pk), excluding input edges: **44 edges for eight sites**, **42 for seven**, or **39 for six**. Thus the edge-palette version leaves four extra units of global Euler slack; the triangle-palette version is neutral. Neither number alone guarantees a face allocation.

## Exact drawings and literal output sites

- **12/46:** private (K_8), two real input edges, private groups 2+6, 3+5, and 4+4 all draw in two layers.
- **13/48:** private (K_7), two real input triangles, groups 2+5 and 3+4 both draw.
- **14/51:** private (K_6), two real four-cliques, groups 2+4 and 3+3 both draw.

A few real comparisons turn cross export into a **named** output. For example, take the 2+6 chart: if one specified actual endpoint of (Q) carries its sole hue absent from (P), join that endpoint to the first (X) site. The other (X) site is now forced to carry that hue, because no (Y) site can take it and the private clique exhausts its entire available palette. This is the native **12/47** chart. The 3+5 and 4+4 versions add two and three actual vetoes: **12/48, 12/49**. A similar partial veto with two selected vertices of a triangle gives **13/50** and **13/52**; **13/53** has a named output branch on each side. In these verified variants the set inequality remains exact and one or two literal readouts are added under precisely stated colour conditions; they do not require equality of any specific input labels.

The checker uses no solver to replay the two independent planar rotations, the underlying incidences, proper ordinary nine-words, the complete legal input colourings up to relabelling, and the conditional export sites. Run `python -S verify.py`. All charts still admit nine colours.

## Constructive use with the moving frame

[Agent A's triangle and pair moves](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/50d08ea97444d3099ac696c6681e85cd5e7995ee) choose a new palette from the retired hues together with one spare. Here the input palettes must differ; that would force the spare into the moving palette and export both the spare and the omitted retired hue. This is an immediate ordinary-colouring implication, not a certificate for a post-hoc gluing. A positive geometric route is to use the move's actual veto edges: under the prohibited equality, some retired and moving labels must agree, so a reader can physically use either representative of such a colour. For example in the native A 19/99 single-veto pair move, if the input pairs agree then the old edge (9,18) forces (9=17) and (15=18) as colours. Eight new clique sites need one contact to each of these two actual label sets, not a complete set of fixed spokes to the four ports. This inference lets the placement vary without weakening the chromatic contradiction in the one relevant branch.
