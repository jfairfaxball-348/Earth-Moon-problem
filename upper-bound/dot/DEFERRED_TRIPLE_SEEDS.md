# Removing tight triple-overlap obstruction by deferred seed colouring

28 December 2026, second hourly session. **New derived structural lemma, not independently refereed.** This extends [TRIANGLE_OVERLAP_COVER.md](TRIANGLE_OVERLAP_COVER.md)'s maximal triple matching reduction. It does not close the 11-colour conjecture, and depends on the no-low-K8 result (Theorem 16). Use order >=17 with the repository's other finite exclusions, or the stated weaker threshold for order >=15 without them. No use of BK9.

## Result

Use the previous hypothetical smallest edge-maximal biplanar counterexample G, H=G[vertices of degree >=13], and family ℱ of induced vertex-minimal non-7-colourable low graphs of maximum degree at most 8. Assume H is 4-colourable. Put h=|V(H)|, e=|E(H)| and q=6h-e.

If all members have order at least 17 and q<=64 (or order at least 15 and q<=56), then either:

- some pair of distinct members shares at least FIVE vertices; or
- a single member F* is fully H-supported in EVERY proper four-colouring of H, i.e. each vertex sees all four H-colours, and it belongs to a pairwise-disjoint family of isolated residual members defined below.

In particular, under either high-graph exclusion from FIXED_OBSTRUCTION.md (D(H) has no K4, or at least three high vertices can individually be sole representatives of a colour), some overlap of at least five is forced. This is stronger than the previous at-most-four overlap conclusion which retained an unresolved triple-membership alternative, for the above numerical range.

## 1. Leave the triple seeds uncoloured until the end

Assume all overlaps are at most four. Recall the proved triple structure: any x belonging to three members belongs to exactly three; its three member-neighbourhoods have size seven, pairwise intersection size three and empty triple intersection. Each pair of its members intersects in four vertices, triple intersection contains just x. The union is its whole 12-neighbourhood: nine distinct neighbours belong to two of its three members, exactly three belong to just one. No vertex can have four memberships.

Choose an inclusion-maximal collection of triple vertices x with their triples of members disjoint. Call these x the seeds, mark their member triples hit, and leave the seeds uncoloured. Seeds are independent and have no high neighbours. The remaining (unhit) family has at most two memberships per vertex, by maximality.

For a vertex of an unhit member call it unsafe if it belongs to two members of any one of the marked triples. It then originally had exactly three memberships including the unhit member. Other vertices of unhit members are safe. A representative from an overlap of two unhit members is automatically safe (otherwise four memberships).

We will select representatives of ALL unhit members, using only safe vertices, and respect the H colours. The seeds can then be coloured afterwards: each seed x can see only a selected vertex among its three neighbours which belong to just one of its matched triple's members. Its nine double-member neighbours cannot be selected as they are unsafe if they belong to an unhit member; no high neighbour exists. Thus at most three neighbours of x are coloured among the selected representatives. Choose a free colour for each seed, independently since the seeds have no edges to each other.

## 2. Unsafe vertices paradoxically supply enough SAFE open pairs

Let R be a member isolated in the unhit family's intersection graph. Suppose R contains an unsafe vertex v, say v lies in F_i,F_j of a matched triple (F_i,F_j,F_k). Apply the triple structure to R,F_i,F_j. There are exactly three neighbours of v shared by R and F_i, and three shared by R and F_j. These two sets are disjoint. Any w in the first set cannot belong to F_j as the triple-member intersection R∩F_i∩F_j is {v}. To be unsafe, w must belong to a further member of the same matched triple: it already belongs to R and F_i and there are at most three memberships, so this further member could only be F_k. There is at most one such w because any triple-member intersection has size at most one. Thus at least two of the three shared neighbours with F_i are safe. Analogously at least two of the three shared neighbours with F_j are safe.

Every one of these at least four distinct safe neighbours belongs to R and a matched member, whose intersection has order <=4. Their G-degree is <=12 and both internal degrees >=7, so they have at most 12-14+3=1 neighbour outside the union of those two members, in particular at most one high neighbour. Consequently in any H four-colouring they have at least three open colours each. The class of safe open pairs of R contains at least 12 elements.

Call isolated residual members of this kind type B, and those containing no unsafe vertex type A. In a type A member all vertices are safe, so its open-pair class is unchanged. The types depend on the fixed matched triples, not on the H colouring.

## 3. Independent transversal or a fixed fully supported type A member

For a fixed 4-colouring of H consider the safe open-pair classes of the isolated residual members. They have pairwise disjoint underlying vertex sets; conflicts join distinct classes when vertices are adjacent and colours equal. Maximum conflict degree is 5 (each underlying vertex has seven or more neighbours in its own member). If there is an independent transversal, select its safe representatives first, then apply the pairwise overlap edge-cover lemma from TRIANGLE_OVERLAP_COVER.md to the nonisolated unhit members. That lemma applies because unhit memberships are pairwise and all overlaps <=4. Its representatives are automatically safe and have available lists relative to H and the isolated selections. Finally colour the seeds by step 1. Four independent colour classes meet every F and contain H, so extend successively to maximal independent sets and 7-colour the residual graph; this yields 11 colours. Contradiction.

Thus for EVERY H four-colouring the safe open-pair graph has no independent transversal. If an empty part exists choose it as witness of size one; otherwise use the Graf–Haxell Theorem 2 total domination witness on m parts, of size <=2(m-1). Write a,b for counts of A,B parts in the witness, m=a+b; P_A,P_B for their safe open-pair counts. Domination gives P_A+P_B<=10(a+b-1). Since every B part has >=12 pairs,
```
P_A <=10(a-1)-2b.
```
In particular a>=1. If a=1 then b=0 and P_A=0, so the type A member in the witness is fully H-supported.

We show a>=2 is impossible in the claimed numerical range. Let N be total order of the a type A graphs of the witness and let r_A be the number of edges between these graphs. All vertices of type A are safe, so counting high neighbours as usual and using the non-Ore 8-critical density inequality from FIXED_OBSTRUCTION.md gives
```
e+(27N-13a)/7+4N-P_A+r_A <=6(N+h)-12
13N-13a-7(P_A-r_A) <=7(q-12).
```
Dropping r_A, substituting the earlier bound on P_A, and using N>=17a (or 15a), yields
```
138a+14b <=7(q-22)       [order >=17]
112a+14b <=7(q-22)       [order >=15].
```
If q<=64 or q<=56 respectively then a<=2. It remains to exclude a=2 and all possible b. The integral edge bound e(F)>=ceil((27n-13)/7) gives e(F)-2n>=30 for n>=17 (>=26 for n>=15), since the expression ceil((13n-13)/7) is nondecreasing. So for the two type A witness graphs
```
q >=72-(P_A-r_A)         [order >=17]
q >=64-(P_A-r_A)         [order >=15].
```
- b>=2: P_A<=6; hence q>=66 or 58 respectively, impossible.
- b=1: P_A<=8. There are at most four dominating pairs, and the B part has at least 12 pairs, none of which can be dominated by a pair in that SAME B part (independent parts in the conflict graph). Thus at least three dominators come from A parts, at most one comes from B. If r_A=0 then A dominators cannot dominate any A pair, and P_A<=5. If r_A>=1 then P_A-r_A<=7. Either way P_A-r_A<=7, implying q>=65 or 57 respectively, impossible.
- b=0: the witness consists of two A parts with no edges within a part. Since there is no empty part in a>=2 witness, choose the two required dominating pairs, one per part. They must have distinct underlying vertices; writing c_i for each vertex's number of neighbours across the two underlying members, domination implies P_A<=c_1+c_2, and r_A>=c_1+c_2-1. So P_A-r_A<=1, impossible under either q threshold.

It follows that a=1 and b=0, with P_A=0 for this colouring. This member is fully H-supported. The isolated residual family is fixed and pairwise disjoint; there cannot be two distinct fully supported members, EVEN with respect to different colourings, since each has at least four high neighbours per vertex. Count edges inside the two members and to H, giving q>=72 (or >=64), contrary to the relevant threshold. Hence a single distinct F* is fully supported for all four-colourings, as claimed. This argument also covers fewer than four actual high colours, when the empty colour already makes full support impossible.

Finish with the two exclusions in FIXED_OBSTRUCTION.md: any degree-8 vertex of F* has exactly four high neighbours forced pairwise different in all proper 4-colourings, so a K4 of D(H). A high vertex which can be its colour's sole representative must be adjacent to all vertices of F*. Three such high vertices violate the biplanar density inequality on F* together with the three vertices. Brooks guarantees a degree-8 vertex in F* since K8 was excluded. This proves the overlap >=5 conclusion when either high-graph condition holds.

## Scope and next gap

This removes the triple-membership obstruction for pair overlaps <=4 within a concrete range of high-graph density. It neither excludes all larger overlaps nor settles the hypothetical graph G. At q=65 (or 57) the mixed A/B case of the counting argument is not excluded as written. The next question is whether the witness can be tightened, e.g. by using the special structure of the safe neighbours in a B part. More importantly, overlap size five loses the exact three-single-member-neighbour property and allows more than three memberships; do not reuse that property outside the proved domain.

Source ingredients: Graf–Haxell Theorem 2, arXiv:1811.02687, Kostochka–Yancey Theorem 6, arXiv:1408.0846, Theorem 16 and lower-order F notes in this repository. This note is a fresh derivation using earlier branch results, not a claim of global novelty.
