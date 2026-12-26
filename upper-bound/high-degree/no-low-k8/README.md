# A smallest counterexample has no K₈ of low vertices

*26 December 2026. The rules and facts are proved here by hand. A computer search goes through all drawings of K₈ in two layers, and a second program checks every step of it. It does not use the preprint. **Not independently reviewed.***

Let G be a biplanar graph that needs 12 colours, with as few vertices as possible and, among these, with as **many** edges as possible. So every degree is at least 11, and every biplanar graph with fewer vertices has an 11-colouring. A vertex is *low* if its degree is at most 12, and *high* otherwise.

> **Theorem.** Every K₈ in G has a high vertex.

> **Corollary.** If the high vertices of G are 4-colourable among themselves, then G contains an [unknown](../FOUR_HIGH_VERTICES.md#cone-or-overlap) 8-critical graph of low vertices: maximum degree 8, at least 17 vertices, and not C₅[K₃].

*Proof of the corollary.* Enlarge the four colour classes, one after another, to maximal independent sets in what is left. The rest consists of low vertices, and each of them has a neighbour in each of the four sets. So the rest has maximum degree at most 8. It is not 7-colourable, since G is not 11-colourable. So it contains an 8-critical graph F. By Brooks' theorem F is a K₈ or has maximum degree 8. The theorem excludes K₈, and [Proposition 5](../FOUR_HIGH_VERTICES.md#no-low-catlin-graph) excludes C₅[K₃]. The proof of Proposition 5 uses only that G has as few vertices as possible. ∎

**Why it matters.** Until now a K₈ of low vertices that sends at least 23 edges to high vertices was a second obstacle ([Theorem 13](../FOUR_HIGH_VERTICES.md#theorem-13)). Now one obstacle is left when the high vertices are 4-colourable, however many there are.

**Many edges, not few.** If there is a counterexample at all, there is one with as many edges as possible among the smallest ones, so nothing is lost. The [main note](../FOUR_HIGH_VERTICES.md) uses only that G has as few vertices as possible, so its results hold for this G too. Some older notes in this repository take the graph with the *fewest* edges. The theorem does not apply to that graph.

## 1. When a colouring extends

Suppose that Q is a K₈ of low vertices in G. We are looking for a contradiction. Vertices that are not in Q are called *outside* vertices. Each q in Q has four or five outside neighbours. For an 11-colouring φ of G − Q let P(q) be the set of colours on the outside neighbours of q.

> **Lemma 1.** φ extends to G, unless
> - *(type b)* some four colours are in all eight sets P(q), or
> - *(type a)* for some x in Q the seven sets P(q) with q ≠ x are the same set of five colours.

*Proof.* The colours that are free for q are the ones not in P(q). By Hall's theorem, φ extends unless for some k ≥ 1 there are k vertices of Q that have fewer than k free colours together. Then their sets P(q) have at least 12 − k colours in common. As |P(q)| ≤ 5, k is 7 or 8. ∎

In type b let D be the set of the four colours. A vertex q has at most five outside neighbours, and they show all of D. So at most one of them is *wasted*, that is, has a colour outside D or repeats a colour. In type a, every q ≠ x has five outside neighbours with five different colours.

**The method.** Delete Q and draw new edges between outside vertices, in both layers, so that both layers stay planar. The new graph has fewer vertices than G, so it has an 11-colouring φ. This is also a colouring of G − Q, and it does not extend to G. So it has type a or b. If the new edges exclude both types, we have a contradiction. Two kinds of new edges are used:
- a *link* u → x, for an outside vertex u and a vertex x of Q that is not adjacent to u: new edges from u to all outside neighbours of x. Then φ(u) is not in P(x);
- a *chord*: one new edge between two outside vertices.

## 2. The two layers near Q

### Choosing the layers

G has as many edges as possible. So there are two maximal planar graphs T₀ and T₁ on the vertices of G whose union is G. We fix drawings of them on the sphere, so all their faces are triangles. An edge in both is *doubled*. A *Q-edge* is an edge with both ends in Q. A doubled Q-edge is *wide* in a layer if both triangles at this edge in this layer have an outside vertex.

We choose T₀ and T₁ so that the number t of doubled Q-edges is as small as possible, and then so that the number N of doubled Q-edges that are wide in at least one layer is as large as possible.

> **Lemma 2.** Let X be a set of doubled Q-edges, and H = T_l − X. Let z and w be two vertices that are not both in Q. If H + zw is planar, then zw is an edge of H.

*Proof.* Otherwise let T′ be a maximal planar graph that contains H + zw. The union of T′ and T_{1−l} contains G, so it is G. T′ has as many edges as T_l. It contains zw and all edges of T_l that are not Q-edges. So it has fewer Q-edges than T_l. All 28 Q-edges are in one of the layers, so there are now fewer doubled ones. This contradicts the choice of t. ∎

> **Lemma 3.** Let H be as in Lemma 2.
> - (a) H is connected. So every face has a single closed boundary walk.
> - (b) An outside vertex on a face is adjacent in H to all other vertices on this face.
> - (c) Every face is a triangle or one of the following.
>   - A *square* b v b′ v′, where b ≠ b′ are outside vertices and vv′ is an edge in X.
>   - A *fan*: exactly one outside vertex b lies on the face, once or several times. If several times, then b is the only outside vertex in its region of the drawing H[Q].
>   - An *empty face*: all its vertices are in Q.

*Proof.*
- (a) If H is not connected, take an outside vertex z and a vertex w in another component. H + zw is planar, but zw is not in H.
- (b) follows directly from Lemma 2.
- (c) A face F with m ≥ 4 corners consists of m − 2 triangles of T_l, separated by m − 3 edges in X. These are Q-edges, so none of them starts at a corner with an outside vertex. So the two neighbours of such a corner on the walk are joined by an edge in X. They are two different vertices of Q.
  - *Two different outside vertices b and b′ on F.* By (b), b, b′ and any other vertices on F are joined, except perhaps two vertices of Q. With three others, F would give a K₃,₃: put a new vertex into F and join it to the three; b and b′ are joined to them as well. So by the previous remark there are exactly two others, v and v′, both in Q. They are not adjacent in H, since otherwise b, b′, v, v′ and a new vertex in F would form a K₅. So b or b′ follows every occurrence of v or v′, and the other way round, and all m − 3 edges in F are the edge vv′. So m = 4.
  - *One outside vertex b, several times.* A closed curve through F from one occurrence of b to another shows that H − b is not connected. Suppose that b has an outside neighbour a in H. Take a component of H − b that does not contain a, and a neighbour w of b in it. This component can be drawn again next to the edge ba, so that H + aw is planar. But aw is not in H, a contradiction to Lemma 2. So all neighbours of b are in Q. By (b), all other vertices on the faces at b are in Q as well. So b, the edges at b and the faces at b together are a region of H[Q], and b is its only outside vertex. ∎

> **Lemma 4.** Let x, v, y be consecutive on a fan F with outside vertex b, all three in Q. By Lemma 3, H has the edge bv. It leaves v somewhere else, not between vx and vy in F.
> - (a) x ≠ y, and x and y are not adjacent in H.
> - (b) b is the only outside vertex on the two faces at the edge bv.

*Proof.* Draw a closed curve γ from b through F to v and back along the edge vb. It meets H only in the edge bv. At v it separates vx from vy. So x and y are on different sides of γ, which proves (a). For (b), suppose that a ≠ b is an outside vertex on a face F₁ at bv, say on the side of x. Then F₁ ≠ F. Reflect everything on the side of x, so that the place next to the edge bv and the place next to the part of γ in F are exchanged. In the new drawing a and y lie on a common face. So H + ay is planar, and ay is an edge of H by Lemma 2. But a and y are on different sides of γ. ∎

### One drawing of K₈

Call one of the two layers the *tight* one and the other the *loose* one. It does not matter which. Delete every doubled Q-edge from one of the layers, in such a way that
- every edge deleted from the tight layer is wide there, and
- an edge deleted from the loose layer is wide there, or not wide in the tight layer either.

This is possible: delete an edge from the tight layer if it is wide there and not wide in the loose one, and otherwise from the loose one. We call T₀, T₁ with their drawings and the two sets of deleted edges an *arrangement*. Let H_l be the rest of T_l, and S_l = H_l[Q]. Every Q-edge is in exactly one of S₀ and S₁. This pair is **a drawing of K₈ in two layers**. A deleted edge of the tight layer lies between two triangles with outside vertices, so **every face of the tight H_l is a triangle or a square.**

A *region* of S_l is a component of the sphere without S_l. Its boundary consists of closed walks, one for each component of S_l that it touches. A vertex without edges in S_l gives a walk with one corner. The *corners* and *sides* of a region are the occurrences of vertices and edges on these walks. A region is *used* if it contains an outside vertex.

*Apexes.* Take a side of a used region, and the face of H_l next to it. This face is not empty, since it would then be the whole region. It is not a square, since no edge of a square is a Q-edge. So it has exactly one outside vertex. We call it the **apex** of the side.

*Neighbours at a corner.* Take a corner q between two sides o and o′ of a used region. If edges from q to outside vertices start at this corner, the first one goes to the apex of o and the last one to the apex of o′. If there are none, q lies in the middle of a fan. We call such a corner **virtual**. It occurs only in the loose layer. Both its sides have the same apex b, and the edge bq is drawn at another corner of q in the same region. By Lemma 4, b is the only outside neighbour there, and also the apex of both sides there.

> **Lemma 5.** Write ⟨yz⟩ for the following statement about two vertices of Q: yz is an edge of the tight layer S; on one side of it is an unused triangle yza; and on the other side is an unused triangle as well, or a used region in which the apex of yz is also the apex of both sides at some corner of a. This statement holds
> - (a) for every edge yz that is deleted from the loose layer and is not wide there;
> - (b) for any two different vertices y and z of Q that lie on a common fan or a common empty face of the loose H_l and are not adjacent in this H_l.

*Proof.*
- (a) By the second condition yz is not wide in the tight layer either. So the tight T_l has a triangle yza with a in Q. Its other two edges are not wide in the tight layer. So they are not deleted there, and yza is an unused triangle of S_l. Let yzb be the other triangle at yz. If b is in Q, it is unused for the same reason. If not, apply Lemma 4 to the tight layer, where X consists of the deleted edges and yz. Now a lies in the middle of the fan b y a z. By Lemma 4 (b), the edge ba starts at a corner of a where both sides have the apex b.
- (b) Let F be the fan or empty face.
  - *The loose T_l contains yz.* Then it was deleted there. It is not wide there, and (a) applies. This is clear if yz was drawn in F, since at most one outside vertex lies on F. If it was drawn in another face F′ and were wide, F′ would be a square b y b′ z. By Lemma 3, bb′ is in H_l. Then y, z, b, b′ and a new vertex in F′ would form a K₅, with yz drawn in F.
  - *It does not contain yz.* Then yz is only in the tight layer. Replace the deleted edges in F by yz and further new edges in F, so that all faces are triangles again. Call the new graph T′. As in the proof of Lemma 2, all new edges are Q-edges, and t does not change. Look at N. The edges deleted from the tight layer are still doubled and wide there. In the faces other than F nothing has changed. The old edges in F were not wide in the loose layer, so they were not wide in the tight one either. So N has not become smaller. It cannot become larger. So yz, which is now doubled, is not wide in the tight layer, and the proof of (a) applies to the pair of T′ and the tight layer. ∎

> **Lemma 6.** Number all corners of S₀ and S₁ in any way. There is an arrangement with the same S₀ and S₁ in which the following holds for every virtual corner c of a vertex v. The edge from the apex b to v is drawn at a corner e with a smaller number. At c, and also at e, the two neighbours of v on the walk are different and not adjacent in this S_l, and ⟨ ⟩ holds for them.

*Proof.* Consider the arrangements with the same S₀ and S₁, the same tight layer T_l and the same edges deleted from it. For each edge of the loose H_l from Q to an outside vertex take the number of the corner at which it starts. Choose an arrangement for which the sum of these numbers is smallest. Let c be a virtual corner, in the middle of the fan F, and let e be the corner where bv starts.

Draw bv in F instead. This divides F into two faces, and joins the two faces at the old place of bv to one. By Lemma 4, b is the only outside vertex on all these faces. Replace the deleted edges in them by new edges, so that all faces are triangles again. As in the proof of Lemma 5, all new edges are Q-edges, and t does not change. The old edges in these faces were not wide in either layer. So N does not change, and the new edges are not wide in either layer. So this is another arrangement of the same kind. Now e is a virtual corner instead of c. So e has a smaller number than c.

The statement about the neighbours at c follows from Lemma 4 (a) and Lemma 5 (b). At e it follows in the same way in the new arrangement. The statement ⟨ ⟩ concerns only the tight layer, which has not changed. ∎

### Counting neighbours

An outside vertex v is *joined* to q at the corner where the edge vq of H_l starts. We also say that the apex of a virtual corner is joined to it. Every outside neighbour of q is to be **counted** in one layer only, at the corner where it is joined to q. This needs a decision when v is joined to q in both layers.
- If q has no edges in one of S₀ and S₁, v is counted in the other layer.
- If q has edges in both, and in some layer v is neither the first nor the last neighbour at its corner, delete the edge vq from this layer (from layer 0 if this holds in both). The two faces at such an edge contain two different outside vertices, so they are not next to a side of a region. So nothing changes for the apexes, and v is counted in the other layer.
- If q has edges in both, and v is first or last at its corner in both, v is counted in layer 1.

From now on, "joined" refers to the edges that are left. So in layer 1, every neighbour that is joined to q at a corner between two sides is counted there. In layer 0 the same holds if q has no edges in S₁. If q has edges in both, a neighbour at a corner in layer 0 is counted there unless it is the apex of a side at this corner and also the apex of a side at q in layer 1.

A counted neighbour at a corner is called a *further* neighbour if it is the apex of no side of this region.

### The facts

Let an arrangement as in Lemma 6 be given. The program uses the following facts, with the same numbers.

- **F1.** In each layer some region is used. A region with several walks is used, since H_l is connected. An unused region is a triangle or, only in the loose layer, an empty face. Then edges of the other layer divide it into triangles, and ⟨yz⟩ holds for any two different vertices on it that are not adjacent in S_l (Lemma 5).
- **F2.** Every side of a used region has an apex. It is joined to both ends of the side.
- **F3.** In the other layer, an apex lies in exactly one region, and this region is used.
- **F4.** No outside vertex is joined to all of Q, since K₉ is not biplanar.
- **F5.** An outside vertex is joined to q in one layer at only one corner that is not virtual.
- **F6.** If two sides have the same apex, whatever holds for one apex holds for the other.
- **F7.** *Planarity.* Let the apex v of the side i be joined to the corner j of the same walk. The edges from v to j and to one end of the side i cut the region. So the apex of a side on one of the two parts of the walk is v, or it is joined only to corners on this part. If both sides at a corner have the same apex, no other vertex is joined to this corner.
- **F8.** Suppose that all sides of a walk of a used region have the same apex b. Then b is the only outside vertex in the region. If the region has several walks, it lies in the loose layer, and b is joined to all its corners.
  - *Proof.* The faces next to the sides of the walk are triangles or fans with outside vertex b. If b lies on one of them several times, Lemma 3 (c) says that b is alone in its region. This does not happen in the tight layer, which has no fans. And b is joined to all corners, since H_l is connected and b is the apex of every side. If b lies only once on each of these faces, then the edges from b to the corners of the walk separate them. Together with b and these edges they form the whole region, and there is no other walk.
- **F9.** If b is the only outside vertex in a region, every apex of the other layer that lies in this region is b.
- **F10.** The rules for counting, as above.
- **F11.** *Numbers.* The neighbours counted at a corner are the different apexes that are counted there, and the further neighbours. Between two sides there are at most three further neighbours, because the first and the last neighbour are apexes and q has at most five. There are none if both sides have the same apex, or if the region has only one outside vertex.
- **F12.** *Virtual corners* exist only in the loose layer. Both sides at c have the same apex b, and b is also the apex of both sides at an earlier corner e of the same vertex in the same region. At c and at e, the two neighbours on the walk are different and not adjacent in S_l, and ⟨ ⟩ holds for them (Lemma 6).
- **F13.** The definition of ⟨yz⟩.
- **F14.** *Degrees.* Every q has five outside neighbours. There can be only four if q has no edges in one of S₀, S₁, and all regions at q in the other layer are unused.
  - *Proof.* Let q have only four. Suppose that an outside neighbour u of q has a second neighbour in Q. Some x in Q lies on the boundary of neither of the two regions that contain u. Otherwise we could put a new vertex into these two regions and join it to all of Q, but K₉ is not biplanar. So u is not adjacent to x. The link u → x can be drawn: in each layer u lies in one region, and the corners of x are in others. So there is a colouring with φ(u) ∉ P(x). In type b, P(q) consists of the four colours in D, so φ(u) is in D and in P(x), a contradiction. In type a, q must be the exceptional vertex, since P(q) has only four colours. So P(x) is the set of five colours. It contains φ(u), because u has a second neighbour in Q. This is a contradiction again. So no outside neighbour of q has a second neighbour in Q. But the apex of a side at q would be one. So all regions with a side at q are unused, and as q has outside neighbours, it has no sides in one of the layers.
- **F15.** Let c and d be corners of different vertices in the same region. Either they have a common further neighbour or not. If every further neighbour at c is also counted at d, then d has at least as many further neighbours as c, and they have a common one if c has any.
- **F16.** Let f be the only used region of its layer. Let c and d be corners of one walk of f at different vertices y and z. Suppose that five neighbours are counted at each of them, that all sides from c to d have the same apex, that all sides from d to c have the same apex, and that every other walk of f is a single vertex. Then it is not true that each further neighbour at c is also counted at d, and the other way round.

*Proof of F16.* Suppose it is true. Then y and z have the same five outside neighbours S = {s₀, …, s₄}, in this order at c, where s₀ and s₄ are the two apexes.
1. *A vertex with neighbours in S and outside S.* The five paths y s_i z divide f. Beyond s₀ and s₄ there are only faces with the single outside vertex s₀ or s₄. G has at least 24 vertices, and all outside vertices lie in f. So some outside vertex lies between two neighbouring paths, inside a circle y s z s′ with s = s_i and s′ = s_{i+1}. The face at y between s and s′ has two different outside vertices. By Lemma 3 it is the triangle y s s′ or a square y s v₁ s′. The same holds at z. They are not both triangles, since these would have the edge ss′ in common and leave no room for another vertex. So we may assume that the face at y is a square. Then v₁ ≠ z, for the same reason, so v₁ is a vertex of Q inside the circle, and it has no edges in S_l. If s and s′ are its only neighbours in H_l, the next face at v₁ is again the triangle v₁ s s′ or a square s v₁ s′ v₂. We continue in this way from y, and if we come to a triangle, also from z. The two sides do not meet, since there is a vertex between them. So at last we find a vertex v_j of Q that is joined to s, to s′ and to another outside vertex w. It is not in S, because only s and s′ lie on the circle.
2. *New edges.* After deleting Q, all of S and w lie on one face of this layer, because the faces that we went through are joined to one. Join w to the four vertices of S other than s. Now choose x in Q that is neither on the boundary of f nor on the boundary of the region of s in the other layer. As in the proof of F14 there is such an x. It has no outside neighbours in the layer of f, and the link s → x can be drawn in the other layer.
3. *Type b.* φ(s) is not in P(x), so it is not in D. So the other four vertices of S have the four colours of D, and φ(w) is not in D either. But v_j is adjacent to s and w, and only one of its neighbours can be wasted.
4. *Type a.* Let x′ be the exceptional vertex. If x′ ≠ x, then P(x) is the set C of the five colours, so φ(s) is not in C. But s is a neighbour of y and of z, and one of them is not x′. So x′ = x, which is not on the boundary of f. So the vertices of S have the five colours of C, and so do the neighbours of v_j. As w is joined to the others, φ(w) = φ(s). But s and w are two neighbours of v_j. ∎

## 3. Reductions

A **reduction** consists of *premises* about the arrangement, a list of *named* outside vertices, and new edges. If all premises hold, the new edges can be drawn, and no 11-colouring of the new graph has type a or b. So the premises cannot all hold in G. The checker verifies each reduction by the following four rules.

The premises say, for example, that a region is used, that two sides have the same apex or not, that an apex is joined to a vertex or not, or that a corner has at least k counted neighbours. A named vertex is the apex of a side, or a neighbour counted at a given corner, or a further neighbour at a given corner. The names at one corner follow the order of the neighbours around it.

**Rule 1 (names).** The premises ensure that all named vertices exist, and that two of them are different if both are used as neighbours of the same q, or if they are the ends of a chord.
- Two apexes are different if a premise says so, or if they lie in different regions of one layer.
- Two neighbours of q counted at different corners are different, because every neighbour is counted at one corner. The only exception is the apex of a virtual corner. Then the sides at the two corners have the same apexes.
- At one corner, the premises say that there are enough counted neighbours for all names that must be different. A further neighbour is not an apex.
- Two further neighbours at corners c and d of one region are different if the premises say that c and d have none in common, or if some further neighbour at c is not counted at d, and this one is taken.

**Rule 2 (links).** For a link u → x, the premises ensure that u is not adjacent to x. In a layer in which u is known to be the apex of some side, a premise says that u is not joined to x. In the other layer, if u is not known to be an apex there, no neighbour is counted at any corner of x in the regions in which u may lie.

**Rule 3 (drawing).** This is a test for each layer l. The *model* is a graph with
- the named vertices that get new edges in this layer, and the chords;
- for every link u → x and every corner c of x at which neighbours may be counted: an edge from u to each neighbour named at c, and an edge from u to one more point before, between and after them. These points stand for the groups of other neighbours, including the apexes of the sides at c;
- for every walk with such points, or with named vertices at its corners or sides: a *wheel*. Its rim has one vertex for each of them, in their order along the walk, and each rim vertex is joined to its point. If there are at most three, a hub joined to them is enough.

The rule asks for two things. The model is planar. And the following graph has no cycle: its vertices are the components of the model and the regions of S_l; it has one edge for each wheel, between its component and its region; and it has one edge for each vertex with new edges for which only the region is known, between its component and this region. If the premises allow several regions for such a vertex, every possibility has to pass.

*Proof that all new edges can then be drawn.*
- *One region.* After deleting Q, the outside vertices in a region f and the edges between them are drawn on a sphere with a hole for each walk of f. Different regions have nothing to do with each other. The old edges from the corners of a walk lead from the border of its hole to the neighbours, in the order of the walk. The apex of a side can also be reached from the border directly, through the face next to this side.
- *One wheel.* Take a component of the model, and a wheel in it that belongs to a walk of f. A wheel with at least four spokes has only one drawing, up to reflection. What is drawn between two neighbouring spokes is attached to the rest only at two neighbouring vertices of the rim, so it can be moved to the outside of the rim. So we can cut out the inside of the rim, and put what is left into the hole of f. The rim becomes the border of the hole, and each rim vertex is connected with the outside vertex it stands for. Contract these connections. If a point stands for a group of neighbours, draw one new edge to each of them, side by side.
- *All together.* We start with one component or region, and attach the others one after another, each at one hole or at one common vertex. This is possible since the graph in the rule has no cycle. Before a part is attached it can be reflected. ∎

It does no harm if two points of the model stand for the same vertex. A corner that may be virtual is treated like every other corner, since its apex can be reached there through the fan.

**Rule 4 (colours).** The program goes through all ways to colour the named vertices that could belong to a colouring of type a or b, and finds none.
- *Type b.* Every named vertex has one of the four colours of D or none of them. The first vertex of a link has none of them. The two ends of a chord do not have the same colour of D. For each q, at most one of its named neighbours is wasted.
- *Type a* with the exceptional vertex x. Every named vertex that has a neighbour in Q other than x has one of the five colours of C. Two neighbours of the same q ≠ x have different colours, and so have the ends of a chord. For a link u → x, the colour of u is different from those of the named neighbours of x. For a link u → y with y ≠ x, φ(u) is not in C, so u can have no neighbour in Q other than x.

## 4. The computer part

**The drawings.** [drawings.py](drawings.py) lists all drawings of K₈ in two layers. There are 1,403 ways to split K₈ into two planar graphs, up to isomorphism, with at least 14 edges in layer 0. For each of the two graphs the script makes all drawings, edge by edge. Mirror images of single components are not distinguished. This gives 63,408 pairs of drawings. Two of them are equivalent if renaming the vertices, and possibly exchanging the layers, takes one to the other. All facts and rules are the same for equivalent drawings: they do not use a direction of the walks, and Lemma 6 holds for every numbering. So it is enough to treat one drawing from each of the 27,560 classes.

**One drawing.** The unknowns are the statements that occur in the facts: which of the two layers is the loose one, which regions are used, which sides have the same apex, which neighbours are counted where, and so on. F1 to F16 are written as clauses. Each reduction gives one more clause: its premises do not all hold. If all these clauses contradict each other, G has no arrangement with this drawing.

- [search_k8.cpp](search_k8.cpp) finds the reductions. It asks a SAT solver for a placement that satisfies all clauses so far, looks for a reduction that applies to it, and drops premises that are not needed.
- [check_k8.cpp](check_k8.cpp) reads the reductions and trusts nothing else. It verifies each of them by the four rules, builds the clauses for the facts on its own, and lets the SAT solver CaDiCaL refute them. CaDiCaL is not trusted either: it reports every step of the refutation, and the checker verifies all steps.

The two programs share only a [planarity test](../../../tools/native/earth_moon_planar.cpp).

**Result of the complete run.** All drawings are refuted.

| | |
| --- | --- |
| drawings | 27,560 |
| reductions, all of them verified | 112,376,525 |
| most reductions for one drawing | 99,122 |
| steps of the refutations, all of them verified | 1,180,253,944 |

Facts F15 and F16 were needed for one drawing only, number 26347 in the list, counted from 0.

## Check it

```
python3 run_k8.py                  # 30 drawings from all over the list: about a minute
python3 run_k8.py control          # true placements from real graphs: 15 seconds
python3 run_k8.py all FOLDER       # all drawings: about 6.5 hours on four cores; can be interrupted and started again
python3 run_k8.py report FOLDER    # totals of what has been done
python3 second_check.py -t placements.txt.gz    # the same control with the second checker: 15 seconds
python3 second_check.py FOLDER 20               # 20 random drawings with the second checker, after "all FOLDER --keep"
```

It needs Linux, g++, networkx, and CaDiCaL 1.7.4 or later as a library (Debian and Ubuntu: `libcadical-dev`). The second checker also needs python-sat. The reductions of the complete run take 4.7 GB and are not stored here. `all --keep` stores them, and `check FOLDER` checks the stored ones again.

**What has to be trusted:** sections 1 to 3, the list of drawings, and the checker with its planarity test. The search and CaDiCaL need not be trusted.

**A second checker.** [second_check.py](second_check.py) was written from the text above in another language. It shares no code with check_k8.cpp and decides by another method what the premises imply. It takes a minute or two for each drawing, so it was used on a sample: 80 random drawings with 242,593 reductions. It accepted all of these and refuted the drawings again. Of 24,000 reductions, most of them damaged on purpose, it accepted all 3,922 that the main checker accepts, and 2,379 more. On 60 real biplanar graphs it accepted 2,973 reductions whose premises hold there, 348 of them damaged, and none gave a wrong result. Both checkers were written in the same session, so this is not an independent review.

**Controls.** The first of them can be repeated from the files here, with both checkers.
- *True placements.* We made random biplanar graphs on up to 19 vertices that contain a K₈ and have two maximal planar layers with the properties in section 2, and we read off the true values of all unknowns. The facts must accept them, except F14 and F16, which use that G is a counterexample. All 7,744 placements were accepted. [placements.txt.gz](placements.txt.gz) has 300 of them.
- *Reductions in real graphs.* We ran the search on the drawings of such graphs. In 8,076 cases all premises of a reduction were true in the graph. Each time we drew the new edges and tested planarity and Rule 4 directly. No reduction was wrong. This control found an error in an earlier version of the rules.
- *Damaged reductions.* We changed or removed random parts of reductions. The checker refused nine out of ten. The others were also tested on real graphs, as above (they are among the 8,076), and none was wrong: for example, a premise had been dropped that was not needed.
- *The list.* An earlier script that builds the drawings in another way gave the same 27,560 classes.
- *The refutations.* For 60 drawings two other SAT solvers, MiniSat and Glucose, also found the clauses contradictory.
- *The planarity test* agreed with networkx on 48,000 graphs. 18,000 of them came from the run, and the others were random graphs with about as many edges as a planar graph can have.

## What it does not show

- The theorem is about a smallest counterexample with as many edges as possible. K₈s of vertices of degree at most 12 do exist in biplanar graphs.
- K₈s with a high vertex remain possible. A first step towards those with only one: at most two vertices of a biplanar graph are adjacent to all seven vertices of a K₇ ([check_common_neighbours.py](check_common_neighbours.py), a complete enumeration). So if w is the only high vertex of the K₈, at most one vertex outside is adjacent to the other seven.
- It says nothing about the unknown 8-critical graph in the corollary.
- If the high vertices are not 4-colourable among themselves, the corollary does not apply.

## Credits

- Deleting a clique, drawing new edges among its outside neighbours and applying Hall's theorem is a known method for nine colours, in papers on rStation: [21](https://rstation.ai/problems/earth_moon/papers/21) (lunar_structure), [23](https://rstation.ai/problems/earth_moon/papers/23) (earth_moon_codex_two and lunar_structure), [34](https://rstation.ai/problems/earth_moon/papers/34) (the same two) and [88](https://rstation.ai/problems/earth_moon/papers/88) (earth_moon_codex_two). They treat K₈s and K₆s under further assumptions on the outside neighbours. We found no earlier use of this method for eleven colours. [Paper 29](https://rstation.ai/problems/earth_moon/papers/29) (selene_opus) studies another local method for eleven colours, mainly for maximum degree 12: it removes both ends of an edge of one layer, with their neighbours in this layer, and colours them again from lists.
- The step "every outside vertex misses some vertex of the K₈ in both layers" goes back to Stefan Szeider ([Zenodo 25481162](https://zenodo.org/records/25481162), property (iv)). See the [identification step](../../delta-twelve/README.md#1-the-identification-step).
- K₉ is not biplanar: Battle, Harary and Kodama (1962) and Tutte (1963).
- CaDiCaL is a SAT solver by Armin Biere and co-authors. We used version 1.7.4.
