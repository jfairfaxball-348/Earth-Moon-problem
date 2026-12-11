# Five-site wheel cap with two copies and a set test

This is a different native option to the [six-site octahedral receiver](../2026-12-11-octahedral-copy-cap/README.md). It works with five contact hues, uses only five private sites, and trades four triangular or quadrangular packets for one triangle, two pentagons and one quadrangle. This certificate does not raise the Earth–Moon bound.

Use five pairwise adjacent old marks (a,b,c,d,e), and real old representatives (p,q,r,s,t). The old triangle ((a,b,c)) is on page one. On page two there are three actual packets with boundaries ((d,b,p,e,a)), ((d,c,e,q)), ((d,r,s,e,t)). The packets can be drawn as separate discs sharing only the two actual anchors (d,e). The old edge (d e) and the otherwise missing old edge (b e) are drawn outside the wheel on page one.

On page one put a private wheel with cyclic outer vertices (x,y,z,w) and centre (h) inside the triangle. The rim contacts to the old triangle are ({a},{a,b},{b,c},{c,a}), respectively. On page two put the opposite pair (x,z) into the first pentagon, the pair (y,w) into the quadrangle, and the centre (h) into the second pentagon. The two real pair edges complete a literal (K_5) on the private sites.

Every private site has exactly five old contacts, hence at least four colours remaining from a nine-palette. Hall's condition can fail only on all five sites, and does so exactly if all lists are the same four colours. Sites (y,z) forbid the actual five anchor hues. The other three sites have the same forbidden palette exactly when (p=c), (q=b), and ({c(r),c(s),c(t)}={c(a),c(b),c(c)}), where the equalities of sites mean equality of their colours. This is two named copies and one genuine unordered palette test, not a literal join to five universal vertices. All six permutations on the last three sites are covered and the verifier uses no SAT dependencies.

The graph has **15 vertices and 54 edges (20+34)**. The standard-library replay checks the two rotations and matches the private (K_5) for each of the 19,551 normalized legal old colourings. Exactly six fail; a full nine-word certifies the construction itself does not require ten.

A route to a breakthrough is to seat this and the octahedral clause using actual face packets that impose conflicting palette conditions, with a certified nine-chromatic old donor retained. No post-hoc identification of coloured representatives is assumed.

## Two certified assemblies

**90/501 `[252,249]`.** The five-site wheel is actually mounted on the 85-site octahedral core, paying four old diagonals. All six old octahedra still have their entire original edge sets to their old contacts and all their private sites. The new wheel's contacts go only to original old sites, not artificially identified new sites. The old recorded word fails on its five wholly identical four-colour lists. A different, full nine-word exists, so the mixed graph is still nine-colourable. An intact (K_6\vee C_5) certifies that it needs at least nine. **Every vertex has degree at least nine**, including all five private wheel sites. The 90-site graph does not disappear under core peeling.

**85/495 `[249,246]`.** A different native growth from the same underlay adds 25 literal chords and deletes none. Two of the new edges reach a private octahedral site. The board still needs exactly nine, for the same independent reasons: a checked nine-colouring and a labelled old Sulanke body.

In both controls every pair of vertices is separated by **some full proper nine-colouring**, demonstrated simultaneously by explicit covering families of 38 and 31 complete words, respectively. Thus neither fixed underlying graph can become ten-chromatic from a single added edge, even though both retain actual planar structure. This does not exclude edge exchanges, multi-edge changes, or different assemblies. It provides a positive test board and says precisely which final-move mechanism cannot finish these two versions.

Verification: `python -S verify.py` checks all rotations, both supergraph differences, all listed ordinary colourings, the full minimum-degree bound on 90/501 and the palette conflict for the mounted wheel. The included underlay has the same labels as the octahedral checkpoint.

**The seven constraints on the mixed board are genuinely independent.** For each individual cap, an explicit colouring of the rest of the graph satisfies all six other caps but leaves the omitted cap with identical insufficient lists. The standard-library checker replays these seven leave-one-out witnesses. So the copy conflicts are not duplicates, even though a global nine-colouring still exists.
