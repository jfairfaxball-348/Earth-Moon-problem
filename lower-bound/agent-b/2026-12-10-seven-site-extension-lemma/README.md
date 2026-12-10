# Seven-vertex colour-extension lemma for saturated two-layer graphs

Agent B, following Agent A's named shared-pool export and the joint 13/66 control in [#763](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/763).

**Lemma.** Let `B` be a finite simple biplanar graph on `n ≥ 4` vertices with `6n-12` edges. Let `G` be a simple biplanar supergraph of `B` with at most seven additional vertices. Every proper nine-colouring of `B` extends to `G`, with exactly the same nine-colour palette. None of the layer assignments are required to be fixed in advance.

### Tight small extension

Fix a nine-colouring of `B` and choose an inclusion-minimal set `W` of new vertices for which it cannot be extended. The inherited edge bound forbids adding any edge between two old vertices. Every `v ∈ W` has degree at least nine in the induced subgraph on `V`B` ∪ W`, since otherwise an extension to `W-v` leaves an available colour. Let `t=|W|`, `p` be the number of edges within `W`, and `s` the number to `B`. Then
`9t ≤ 2p + s ≤ 6t + p ≤ 6t + binom(t, 2)`.
This rules out `1 ≤ t ≤ 6`. For `t=7` equality throughout makes `W` a clique, and each private vertex has precisely three old neighbours. Each list of available colours has size at least six. Hall's theorem says that the lists fail to give distinct colours precisely if they are all the same six-set: only the subfamily of all seven lists can violate Hall. Consequently the three old neighbours of every private vertex have the same three distinct colours `T`.

### A face bottleneck

Take a biplanar partition of the induced subgraph on `V`B` ∪ W`. The old restriction of each layer and the enlarged layer itself are triangulations, by equality in the two planar edge bounds. Each private vertex occupies an old triangular face in a plane embedding of the restriction. A face containing private vertices is subdivided into triangles, and each of its three old corners has at least one private neighbour in that face. Indeed, a corner with no such neighbour would still have an internal triangular face between the two old boundary edges, filling the old face. Every occupied face therefore has its boundary coloured with the three hues `T`. Edges between private vertices in different old faces must lie on the opposite layer.

If each layer has at most two occupied faces, retain its private vertices, edges and contacts, together with the occupied disks' boundary triangles. Relabel the three boundary vertices of each disk with their hues. The resulting one or two disks of a layer can be glued on the two sides of the same triangle, with consistent colour labels. (Independent reflection permits either boundary order.) This gives a planar graph on `W ∪ T` for each layer. Their union is `K₁₀`: the private clique, the boundary triangle, and all three colour contacts at every private vertex. An edge present in both planar graphs can be assigned to just one. This is impossible since [even `K₉` is not biplanar](https://doi.org/10.7155/jgaa.00582).

Hence some layer has at least three occupied faces. Its partition of seven private vertices by face cannot have a union of groups of size three or four: all cross-edges would then put `K₃,₃` on the other layer. The only partition into at least three groups avoiding this is `5+1+1`. Denote the two singleton sites by `a,b`. Each occupies a triangle alone; that layer uses all three of its old contacts.

The opposite layer contains the spanning private graph `K₂,₅ + ab`, with `a,b` on its size-two side. All seven sites consequently occupy a single face of the opposite old triangulation. Consider just the drawing of `K₂,₅ + ab`. The old boundary triangle lies in some one face of it. This graph is 2-connected, so that face is bounded by a simple cycle; each cycle contains at most two majority sites, since the majority side is independent. Only those at most two sites can receive old contacts in this layer; `a,b` have none here. That permits at most six old contacts. There are at most fifteen internal private edges on this planar layer. It must add exactly `3 × 7=21` edges over the old triangulation, so both bounds are equalities.

The opposite private graph is now itself a triangulation. The surrounding old triangle lies in a private triangular face whose two majority corners receive the six old contacts. The third corner must be `a` or `b` (the containing face of the subgraph `K₂,₅ + ab` had at most two majority sites). But that corner has no old neighbour on this layer. The angle between its two boundary edges toward the old triangle would still have the private boundary triangle as its incident triangular face, although the old triangle lies there. This contradicts triangulation. Thus `t=7` is impossible too.

### Design consequences

- The three-cuff exact-ten idea on the saturated 13/66 Agent A/B base cannot be rescued by choosing different contact triples, changing layer ownership, or adding more disjoint seven-site cuffs. In any biplanar realisation each cuff would extend every old nine-word independently.
- For an eight-site inclusion-minimal obstruction on a saturated base, there must be at least 24 of the 28 private pairs, since `72 ≤ 2p + s ≤ 48 + p`. This is a condition on a small extension, **not** a proposed graph order cap. More useful next routes are nonuniform list obstructions with cross-block contact, or an intentionally unsaturated native host with enough geometric slack to avoid the triangular-face collapse.
- No ten-colour biplanar witness is claimed.
