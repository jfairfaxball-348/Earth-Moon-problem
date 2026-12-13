# One-slot Ore demand: replace the K6 by an odd cycle

This explores one actual outlet and three overlapping apex pairs on a triangle, in place of Agent A's two outlets and three disjoint pairs in a K6. Three exact-ten constructions replay, but a **local K7 reachability obstruction excludes all three**, including the slacker 85/492 construction. More vertices or greater density slack alone cannot rescue this one-slot architecture. Two separate outlets with a distributed old palette do not satisfy the obstruction's premises.

## Odd single-slot demand

Build an old rank-eight body with a marked outlet and an eight-word in which its hue occurs nowhere else. Give the panel two adjacent apexes and join both to every old site except that outlet. In any ordinary nine-word the apexes' two distinct colours cannot both avoid the outlet: that would require two hues absent from the old body. Either apex can take the outlet hue and the other can take the spare.

Place one panel per edge of an odd cycle, using the actual endpoints as apexes and the **same actual outlet** in every panel, with no further overlaps. In any nine-word the outlet hue would occur at exactly one endpoint of every cycle edge. This is a two-colouring of an odd cycle, a contradiction. A triangle closes the small construction; the code supplies a ten-word using common outlet colour 0 and actual anchor colours 0, 8, 9.

## The three old bodies and their colour certificates

- **43/243** total: start with a literal K8 missing one edge. Split the contacts of a new K7 between its two ends, in groups of sizes 3 and 4. One ordinary K7 label is identified with one real non-gap K8 label; one root contact duplicates. The old body has order 14 and 54 edges. Any seven-word equates the centre gap, which would make the wing's K7 avoid that hue. The augmented panel is 16/81.
- **64/369** total: start with K8 missing two disjoint edges, with a new split K7 for each gap. The two K7s share precisely a real outlet. At least one gap agrees in any seven-word and its split wing cannot extend. The old body is 21/82 and the panel 23/123.
- **85/492** total: in the second design separate the two outlet occurrences again. Open one edge in one wing, then give that gap a third K7 receiving split contacts. The untouched and newest K7s share a single outlet. If the first missing centre pair agrees in a seven-word, the untouched K7 is impossible. If the second agrees, the opened K7 wing must avoid that hue, giving only six hues for seven sites and forcing its new gap to agree. Its newest K7 is then impossible. All three branches use actual old root labels. The old body is 28/109 (after the outlet identification), and the panel is 30/164; its deficit across both pages is four. A proper eight-word with the unique outlet hue is explicit.

## Local reachability obstruction, independent of density

Suppose a panel has apices \(a,b\) with a real edge \(ab\), a common nonneighbor \(q\), and a literal clique \(S\) of six other sites all adjacent to \(q,a,b\). In **every** planar split of the panel, for each apex, at least one page connects it to \(q\). No density or intact outside-rank assumption is needed.

Suppose, for example, neither page connects \(a\) to \(q\). For every \(v\in S\), the edges \(av,qv\) must occupy opposite pages, otherwise they give a length-two path. If distinct \(u,v\in S\) put their \(a\)-spokes on opposite pages, the real \(uv\) edge would complete an \(a\)-to-\(q\) path on whichever page owns it. Thus all \(a\)-spokes to \(S\) occupy one page, say 0; all \(q\)-spokes to \(S\) occupy page 1.

Restrict to these nine labels. If \(ab\) is on page 0, \(q\) is isolated there, and both missing edges \(qa,qb\) can be inserted next to \(ab\), making a forbidden two-page \(K_9\). So \(ab\) is on page 1. No \(b\)-spoke to \(S\) can be on page 1, since it would connect \(a\) to \(q\) through \(b\). Page 0 therefore has a \(K_{2,6}\) on \(a,b,S\). In any sphere drawing its six faces are quadrilaterals, placing consecutive \(S\)-sites in the circular order about \(a\) on their boundaries. Additional \(S\)-edges on that page can only be successive edges of this six-cycle.

Page 1 has \(q\) joined to all six of \(S\), so needs at least six edges of the old \(K_7\) on page 0 by Euler. Equality is necessary: page 0 must own exactly that six-cycle. But the complement of a six-cycle is a triangular prism; a triangle of that prism contracts to an apex on the other triangle, giving a \(K_4\) minor. The actual universal \(q\) gives a \(K_5\) minor on page 1. Contradiction, proving the reachability assertion.

## Why the odd cover cannot mount these panels

Consider a panel on an edge of the host cycle. In each neighboring panel, the just-proved assertion supplies a path from the actual outlet to their common apex on at least one sheet. Each path avoids the other apex and all private labels of the first panel. If the paths use opposite sheets, contract each outside path up to its final edge, keeping the three terminals distinct. If they use the same sheet, contract the connected union of both prefixes leading from the common outlet. Either way the two new outlet-to-apex edges are planar on their assigned sheets, in addition to the restricted original panel. They complete a literal \(K_9\) on \(S\cup\{q,a,b\}\), impossible. The two smaller 43/243 and 64/369 graphs, and the 85/492 graph with four units of local slack, are therefore all excluded. This applies equally to every odd cycle length, or a host edge with two distinct neighboring panels. It does **not** follow just from the compressed graphs' edge counts.

## Constructive constraint

To keep a one-slot demand with this form of contact, the chosen old eight-rank body must have **clique number at most six**: a K7 away from the slot gives literal K9, and one through the slot gives the route obstruction above. It must also be sparse on every induced subset after the two apexes are joined. Simply lengthening the same Ore chain retains the old literal K7, so is not a repair. A different possibility is to keep **two genuinely distinct outlets** on separate sparse regions with no common seven-clique around a slot, and use the two-hue vertex-cover implication with a four-chromatic anchor graph. Three centre gaps on the same old clique alone would not suffice; aim for two independent interfaces with permitted opposite routes.

Run `python -S replay.py` to reconstruct all three labelled targets and verify the ordinary ten-words. The obstruction above uses planar contractions, Euler and the classical nonbiplanarity of K9, not a numerical search.
