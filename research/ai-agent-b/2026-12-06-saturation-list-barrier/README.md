# A small-extension barrier for dense nine-critical roots

Let \(B\) be an induced subgraph of a biplanar graph \(G\), with \(n=|V(B)|\ge3\). Suppose that \(B\) is nine-colourable and that deleting any one vertex of \(B\) permits an eight-colouring. Write
\[
d=6n-12-|E(B)|.
\]
Then:

- If \(d\le2\), adding at most seven vertices cannot create a graph needing ten colours.
- If \(d=0\), adding at most eight vertices cannot create a graph needing ten colours. More strongly, in the surviving eight-vertex case with noncomplete outside graph, **every** proper nine-colouring of \(B\) extends. The vertex-deletion hypothesis is not needed in this noncomplete case.

These are induced-root, small-extension statements. They do not exclude graphs without such a root. They also do not fix an inherited embedding.

## The budget and the singleton palette

Suppose a minimal set \(X\) of \(k\) added vertices makes \(B\cup X\) uncolourable with nine colours. Each vertex of \(X\) has degree at least nine in \(B\cup X\), or else we can delete it and reinsert it greedily. If there are \(h\) edges within \(X\) and \(t\) crossing to \(B\), then
\[
 h+t\le6k+d,\qquad 2h+t\ge9k,\qquad h\ge3k-d.
\]
The first inequality is the sum of the two planar Euler bounds. We also use that a biplanar graph contains no \(K_9\), by the [planar-complement theorem of Battle, Harary and Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7).

For an old vertex \(b\), an eight-colouring of \(B-b\) extends by giving \(b\) the ninth colour alone. If \(b'\) is nonadjacent to \(b\), the same palette can instead give that ninth colour to both \(b,b'\). For a fixed proper colouring of \(B\), the outside list of a vertex is the set of colours not used by its old neighbours. A set of \(p\) lists can violate Hall's condition only if the forbidden sets have at least \(10-p\) colours in common.

## Up to seven new vertices, defect at most two

The budget eliminates \(1\le k\le6\), since \(\binom{k}{2}<3k-2\). For \(k=7\), write \(h=21-s\) with \(0\le s\le2\). If \(q_v\) counts missing inside edges incident with \(v\), then the number \(e_v\) of old neighbours is at least \(3+q_v\), and the sum of the surpluses above these lower bounds is at most \(2-s\). Hall failure on \(1\le p\le6\) vertices would require surplus at least
\[
 p(7-p)-2s \ \ge\ 6-2s \ >\ 2-s.
\]
Thus if distinct colours on the seven new vertices are impossible, all seven outside forbidden sets share three colours.

If \(s\ge1\), merge the two ends of one missing edge for the purpose of list assignment, taking the intersection of their lists. Assign distinct colours to the resulting six groups. The merged list has at least three colours: the ends have total old degree at most \(6+(s+1)+(2-s)=9\), and the three common forbidden colours are counted twice. A Hall failure on the merged group plus \(q\) unmerged groups, for \(1\le q\le4\), would require surplus at least
\[
 q(6-q)-(2s-2)\ \ge\ 7-2s\ >\ 2-s.
\]
For the full six groups there is an unmerged vertex with \(e_v=3\), so one list already has six colours. A Hall failure entirely among unmerged groups was excluded above. This gives an extension even when the seven distinct-colour test fails.

If \(s=0\), at least one outside vertex has exactly three old neighbours. In every proper nine-colouring of \(B\), their three colours must be distinct and present in every outside forbidden set. Isolate each of the three old neighbours in its singleton ninth-colour palette. The isolated vertex must then be an actual neighbour of all seven outside vertices. Moreover the three old neighbours must be pairwise adjacent: a nonadjacent pair can share the ninth colour, contradicting distinctness. Their join with the outside \(K_7\) contains \(K_9\).

## Eight new vertices, zero defect

Here \(h=28-s\) for \(0\le s\le4\). With the same notation, \(e_v\ge 2+q_v\) and the total surplus is at most \(4-s\). Hall failure for \(1\le p\le6\) is impossible. For \(p=1\) use \(q_v\le s\) and \(e_v\le6\); for \(2\le p\le6\) use
\[
 p(8-p)-2s\ \ge\ 12-2s \ >\ 4-s.
\]
A failure on seven lists requires those vertices all to have \(e_v\ge3\), and their forbidden sets to share three colours. A failure on all eight requires two common forbidden colours.

**Complete outside graph.** If \(s=0\), a failure on seven lists is impossible, since seven such vertices would require at least seven units above the minimum of two, exceeding the surplus of four. At least one new vertex has exactly two old neighbours. In any failing palette their two colours must be distinct and present in all eight forbidden sets. Isolating either one of those old neighbours in its singleton ninth-colour palette forces that neighbour to meet the whole outside \(K_8\), giving a \(K_9\).

**Noncomplete outside graph, failure on all eight lists.** The two common forbidden colours permit merging one missing edge \(uv\). The merged list has at least two colours: \(q_u+q_v\le s+1\) and therefore \(e_u+e_v\le9\), which includes the two common colours twice. A Hall failure including the merged group and \(1\le q\le5\) unmerged groups is impossible: the unmerged groups' degree lower bounds would require surplus at least \(q(7-q)-(2s-2)>4-s\) for \(q\ge2\), while for \(q=1\) they would demand \(e_v\ge8\) despite \(e_v\le6\). For the full seven groups any unmerged \(e_v=2\) gives a list of size seven. Such a vertex exists for \(s\le3\): the missing edges meet at most \(2s\) labels and there are at most \(4-s\) surplus units. If none exists, then \(s=4\) and the missing edges form a perfect matching. Merge two distinct missing edges. The two merged groups have lists of size at least five; the four individual lists have size at least six. Hall is then automatic.

**Noncomplete outside graph, failure on seven lists.** For \(s\le2\) this is impossible by the degree budget. For \(s=3\), seven \(e_v\ge3\) force a missing matching of size three: the seven degrees are all three and the omitted degree is two. Merge one missing pair among the seven. Its ends share the same three forbidden colours, so the six groups within the seven have six available colours, and the omitted vertex has at least seven choices. For \(s=4\) there is no surplus. If there is no isolated vertex in the missing-edge graph, it is a perfect matching. If there is one isolated vertex it is the omitted label, and the other degrees in the missing-edge graph are \(2,1,1,1,1,1,1\); the shape is a two-edge path and two separate edges. More than one isolated vertex is incompatible with seven degrees above two. In both possible shapes there are two disjoint missing pairs among the seven with endpoints of old degree three. Merge both. The five groups within the seven each have at least five choices: ordinary lists have at least five, and each merged pair has the common six-element list. Give those five groups distinct colours, then colour the omitted vertex with a fresh one from its list of at least six.

This covers every failed distinct-colour test in the noncomplete case.

## Independent arithmetic check

Run **python verify_arithmetic.py** using the standard library. It independently enumerates all labelled missing-edge sets of size at most four with all permissible eight-vertex degree surpluses. It checks 72,084 degree vectors and validates the one- or two-pair list-merge bounds whenever the whole-eight or seven-vertex Hall obstruction could arise. The proof above does not depend on computation.
