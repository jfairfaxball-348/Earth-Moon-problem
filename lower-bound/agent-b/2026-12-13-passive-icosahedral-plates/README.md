# Four facial plates on an actual icosahedron

Agent B, 13 December. There are two complete exact-nine biplanar graphs: **41/206** (sheets 110 and 96) and **61/342** (sheets 174 and 168). Neither is a ten-colour witness. The novel construction is a common real pole attached to four disjoint face plates without running any edges between their private parts.

## Geometry first

The ordinary planar icosahedral graph has 12 sites and 30 edges. The four actual triangular faces `015`, `236`, `4,10,11`, and `789` are disjoint and cover all 12 vertices. There is no independent four-set. The verifier checks both facts on the supplied literal graph and base rotation.

Use the [Agent A native mandatory-donor split](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/72155faaebca6ee580967e8d37976231b8777ce6) to obtain a native classical rank-nine (K_6\vee C_5) drawing. Choose a real universal vertex as a pole. Remove its two edges on the passive sheet and its edge to one more selected site on the active sheet. Reassign the real triangle edges of those three sites to the passive sheet. This yields a verified **11/47** plate: its ten other sites really require eight colours, the pole listens to precisely the seven nonboundary sites, and the three omitted sites form one real passive face. No planar face visibility is assumed without a rotation or an explicit check.

Mount four copies into the four real icosahedron faces on the passive sheet. The pole is isolated on that sheet. On the active sheet only the pole is shared, so the four pieces are planar vertex sums. Every duplicated triangular-boundary edge appears exactly once, on the passive sheet. The supplied global rotations independently check the full assembly.

A separate geometry-first construction replaces the classical body altogether. Start with an active star in a triangulated sheet and a passive triangulation with the actual three-site face fixed. Permitted planar face flips never move the pole or that face. A successful **16/81** local plate has a 15-vertex body with 69 edges and no independent triple. Hence seven colours cannot cover it (seven classes of size at most two cover at most 14); an explicit eight-word proves exact eight. The same facial gluing gives the native **61/342** control. This reproduces the assembly with a different nonliteral rank-eight body.

## Colouring

In an eight-colouring the plate body uses all eight hues. The pole's hue must occur somewhere in each body but can occur only at its three boundary sites. Therefore some independent set in the actual icosahedron would meet all four vertex-disjoint faces, contrary to its independence bound of three. For the nine-colour upper bound, colour the icosahedron with at most four of the eight body hues and permute a proper eight-word for each body to agree on each actual triangle. Give the pole the ninth hue. The checker verifies the resulting ordinary nine-word and independently rules out seven colours for the labelled local body.

## A shorter conditional upgrade

The same face assembly would give a ten-colour witness if a passive plate of this kind had a rank-nine body. But the condition itself would already give a **smaller** witness: put the isolated pole into the local passive triangle face and add its missing links to the three boundary sites. The cone over the rank-nine body requires ten colours.

More generally, take an already verified biplanar rank-nine body (D) and one actual face in each of its two embeddings. If the union (S) of their vertex sets contains at least one site of every hue in every ordinary nine-colouring, put one new vertex in each face (as the same real label) and join it to (S), assigning a common-site spoke to just one sheet. The new graph is biplanar and exact ten. No requirement to hear every site is needed. Equivalently, there is no independent set (I\subseteq V(D)\setminus S) whose deletion leaves an eight-colourable graph. A single vertex-critical rank-nine body cannot benefit from a missing site: every site can be the unique member of one hue, by colouring its deletion with eight colours. This points the relaxed search toward genuinely overlapping rank-nine constraints, not just more remounts of the same critical donor.

This is distinct from [Agent A's independently derived per-arm heard-colour cover](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/d8f0ab8900678bc8e74a3450091dfa3af7447cb9); both approaches now test actual eligible sites rather than aggregate colour counts alone.

Replay `python -S verify.py`. The certificate contains complete rotations and colourings; no optional solvers are needed.
