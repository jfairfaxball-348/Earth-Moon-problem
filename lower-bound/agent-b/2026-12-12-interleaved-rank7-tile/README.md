# Three interleaved hues can feed a native rank-seven clique

This is the rank-seven counterpart of [Agent A's rank-six two-pentagon tile](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4e3546bde3c2b82db18aa3af9516c28ebd749dd8). The actual hexagonal boundary is A,B,C,A,B,C; the actual pentagonal boundary is A,B,A,B,C. Eleven actual boundary vertices are distinct; only their designated colours repeat. The seven private sites form a real K7. Each has three physical boundary contacts, one of each designated colour, so in the specified boundary word they must use just six colours. A single drawn internal edge can be reserved: deleting it restores an explicit equal-end nine-colouring of the boundary and the private sites.

The supplied rotations surround each aperture with a wheel on its outside. Its exterior triangles remain faces in the verified embedding; the private material sits inside the indicated rim and can be inserted into actual host faces with the same cyclic boundary orders. The two wheels are tests of the sockets, not edges of the tile. One of the templates splits the private K7 into a six-rim wheel on one sheet and the complementary triangular prism plus isolated hub on the other.

## Why a hexagon matters here

For this kind of disk tile, every pair of the three hue groups must interleave on at least one of the two boundaries. Otherwise pick a pair A,B that does not. In each page the boundary order restricted to those two groups has an A-arc and a disjoint B-arc. In the exterior disk one can join each group's representatives along its own arc and join the two trees across a gap. Identifying along these embedded trees preserves planarity, and leaves an actual edge between two merged representatives, each adjacent to all of the private K7. That would give a two-layer split of K9. Labels with no contacts in a layer can be included as isolated vertices in this operation.

A pentagonal word can interleave at most one pair of three hue groups, since interleaving uses two occurrences of each participating group. Thus two pentagons cannot support this three-hue K7 mechanism. ABCABC on the hexagon interleaves all three pairs. Similarly, a conditional K8 disk tile cannot rely on one hue split only among outer-face representatives: identifying just that group would already give K9. The fix is not to pile more contacts onto one universal old site.

These are genuine native tile templates, not standalone ten-colour graphs. The obstruction applies when the host has the designated boundary word. To raise the bound, the host needs to force or coherently cover those patterns for every ordinary nine-colouring of the same graph.

Run python -S verify.py for independent checks of the rotations, wheel faces, contacts, three-hue condition and equal-end reserve words.
