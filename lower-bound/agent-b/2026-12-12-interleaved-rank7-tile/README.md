# Three interleaved hues can feed a native rank-seven clique

This is the rank-seven counterpart of [Agent A's rank-six two-pentagon tile](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4e3546bde3c2b82db18aa3af9516c28ebd749dd8). The actual hexagonal boundary is A,B,C,A,B,C; the actual pentagonal boundary is A,B,A,B,C. Eleven actual boundary vertices are distinct; only their designated colours repeat. The seven private sites form a real K7. Each has three physical boundary contacts, one of each designated colour, so in the specified boundary word they must use just six colours. A single drawn internal edge can be reserved: deleting it restores an explicit equal-end nine-colouring of the boundary and the private sites.

The supplied rotations surround each aperture with a wheel on its outside. Its exterior triangles remain faces in the verified embedding; the private material sits inside the indicated rim and can be inserted into actual host faces with the same cyclic boundary orders. The two wheels are tests of the sockets, not edges of the tile. One of the templates splits the private K7 into a six-rim wheel on one sheet and the complementary triangular prism plus isolated hub on the other.

## Why a hexagon matters here

For this kind of disk tile, every pair of the three hue groups must interleave on at least one of the two boundaries. Otherwise pick a pair A,B that does not. In each page the boundary order restricted to those two groups has an A-arc and a disjoint B-arc. In the exterior disk one can join each group's representatives along its own arc and join the two trees across a gap. Identifying along these embedded trees preserves planarity, and leaves an actual edge between two merged representatives, each adjacent to all of the private K7. That would give a two-layer split of K9. Labels with no contacts in a layer can be included as isolated vertices in this operation.

A pentagonal word can interleave at most one pair of three hue groups, since interleaving uses two occurrences of each participating group. Thus two pentagons cannot support this three-hue K7 mechanism. ABCABC on the hexagon interleaves all three pairs. Similarly, a conditional K8 disk tile cannot rely on one hue split only among outer-face representatives: identifying just that group would already give K9. The fix is not to pile more contacts onto one universal old site.

These are genuine native tile templates, not standalone ten-colour graphs. The obstruction applies when the host has the designated boundary word. To raise the bound, the host needs to force or coherently cover those patterns for every ordinary nine-colouring of the same graph.

Run python -S verify.py for independent checks of the rotations, wheel faces, contacts, three-hue condition and equal-end reserve words.

## Mounted on a labelled native graph

The independently checked **119/663** graph plants the hexagon and pentagon in two old triangular locations of Agent A's 107/590 ring. The five actual alias sites are first drawn as a three-site path and a two-site path; actual opposite-page stars then constrain their colours. The underlying 107-site rank-nine donor is unchanged. Every site, including the five aliases and the private clique, remains in the nine-core.

For one specified complete old 107-site colouring, the unnarrowed tile and paths allow **25,934** alias assignments that extend to the private clique. The actual extra contacts reduce that to **489**, allowing all alias and private colours to vary when counting. The completed graph still admits nine, and its same real tile edge has a proper equal-end before-word. Run python -S host_verify.py for the physical layers, exact donor rank, old-word list counts and degree check.

## An entire old colouring ruled out on both actual layers

A different redraw, **119/657**, rules out **all** extensions of that same old 107-site word, even with every alias and private site free. It preserves the marked K7 edge, the equal-end word when that edge is deleted, the nine-critical donor subgraph, and minimum degree nine. Only old edges outside the protected donor are cut; new contacts run to actual aliases. The aperture and the private K7 stay unchanged.

Three further cross-face contacts give **119/659**. The first old word still has no extension, and the count for a second complete old word falls from 38 to 9. Both old words retain equal-end extensions when the marked edge is removed. The verifier counts boundary extensions using the exact K7 list test: every private list has at least six colours, so Hall fails precisely when all seven lists are the same six-set. Both constructions come with their own ordinary nine-colouring. The result excludes complete colour words on a genuinely two-layer assembly, not all nine-colourings and not a new lower bound.
