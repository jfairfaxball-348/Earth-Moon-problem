# Agent 4 — Independent-set contraction, palette compatibility, and a sharp obstruction

**9 December 2026.** Status: exact all-order reductions and negative controls; **no improvement** to the universal 9–12 interval. Sources: `AGENTS.md`, `upper-bound/START_HERE.md`, `research/S006_PALETTES.md` through `S010_SIMULTANEOUS_EXTENSION.md`, `research/S023_UPPER_VS_LOWER_AUDIT.md`, and the 8 December Agent C Critical Bridge / six-way relay / Colour Lock work. Source-stated Szeider (2026): biplanar graphs with independence number <=2 are 9-colourable; no independent replay of the 2.2 GB archive here.

## 1. An exact independent-set bridge (proved; no novelty claim)

For any finite graph G and integer k>=2:

> G is k-colourable **if and only if** V(G) can be partitioned into an independent set I and a (k-1)-colourable induced subgraph G-I.

This is immediate from the k colour classes. The point is the quantifier: existence of a *large* independent set or a strategically selected local support does **not** supply the required (k-1)-colourability. Even a maximal independent set need not work. Thus the assertion that every biplanar G has some I with G-I eight-colourable is **exactly equivalent** to universal nine-colourability, not a weaker stepping stone without an independently established selection principle.

A useful, distinct sufficient condition is that G-I is (k-2)-degenerate: then it is (k-1)-colourable and reintroducing I proves chi(G)<=k. For k=11 this needs a removable independent set leaving a **9-degenerate** graph; for k=9 it needs a **7-degenerate** remainder. This is a genuine combinatorial search target, not an unconditional property of thickness two. Degree counting alone gives only 11-degeneracy in the original graph.

## 2. Critical independence constraints (proved)

Let G be vertex-(k+1)-critical: chi(G)=k+1 and chi(G-v)<=k for every v. Then for **every independent set** I:

> chi(G-I)>=k.

Proof: if chi(G-I)<=k-1, give all of I a new kth colour, contradicting chi(G)=k+1. On the other hand, for every **nonempty** independent I, choose v in I. Since G-I is a subgraph of G-v, chi(G-I)<=k. Therefore for every nonempty independent set I,
>
> **chi(G-I)=k**.

This striking equality is purely graph-theoretic and follows already from vertex criticality; it is **not** new evidence toward 11-colourability. In particular in a hypothetical 12-critical biplanar graph, removing ANY nonempty independent set leaves an 11-chromatic (and biplanar) graph. Merely exploiting Szeider's alpha<=2 result or large independent sets cannot produce a 10-colour residual.

A more informative *global compatibility invariant* is the following. Fix an independent set I in vertex-(k+1)-critical G and a proper k-colouring phi of G-I. It is **invalid** to infer that every vertex in I sees every one of the k colours. To see the logical failure, assigning a missing colour to one r in I and assigning the remaining vertices a new (k+1)th colour constructs only a (k+1)-colouring, which is no contradiction. For I={v} alone, however, the k-colouring of G-v must be rainbow on N(v), otherwise it extends G with k colours. The valid statement holds only for I={v}: every k-colouring of G-v uses all k colours on N(v), as otherwise it extends to G. For larger I one needs an additional coupled assignment theorem.

## 3. Negative control: a universal pair-merging proposition is false even on planar graphs

Take P_3 with vertices a-b-c, edges ab,bc. In every proper 2-colouring, a and c have the same colour, but in some proper 3-colourings they differ. Thus a pair's forced equality depends on the *fixed palette size*. One may not promote a verified all-nine-colour terminal relation into an arbitrary-palette identification without an argument preserving the nine-colour context.

More decisively, take one edge a-b and an isolated c; mark B1={a,c} and B2={b,c}. Both boundaries individually admit a repeated colour, but requiring both forces phi(a)=phi(c)=phi(b), violating ab. This is the S010 negative control: no theorem that selects all locally feasible boundary repeats simultaneously can hold without shared interface restrictions. The example is planar, so thickness two **alone** does not rescue the generic formulation. It does not satisfy the low-block, degree or criticality hypotheses of an Earth–Moon counterexample.

## 4. A nontrivial independent-transversal *sufficient* theorem (proved)

Let G be any graph and let H be an induced subgraph which already has a proper k-colouring phi. Let R=V(G)\V(H) be independent. For each r in R set
  L(r)={1,...,k} minus phi(N_G(r) intersect V(H)).
If every L(r) is nonempty, phi extends to a proper k-colouring of G (colour each r independently using any permitted colour). Conversely, if phi extends while keeping H fixed, every L(r) is nonempty. This is an exact equivalence, not a thickness-two theorem.

For R independent and k=11, the only obstruction to a **fixed** H-colouring is a vertex r seeing all eleven colours. It is therefore enough to find **one** independent R and **one** 11-colouring of G-R for which every r sees at most ten colours. This is equivalent to an 11-colouring of G and not yet an all-order advance. The useful potential strengthening is to find R from *two-layer geometric structure* and prove palette omission by a separate theorem. Without such a theorem the criterion is tautological.

## 5. A better forward route: geometry-conditioned separator compatibility

The lower team has established a useful warning: when two nine-colourable modules overlap on at most two terminals, every **allowed** distinct/equal terminal relation may be aligned by globally permuting nine colours, but in cycles the pairwise alignments need not satisfy every interface together. This suggests an exact positive theorem under **tree-shaped interfaces**:

**Tree-gluing lemma.** Suppose G is a union of induced subgraphs G_t indexed by nodes of a tree T, with:
(i) the bags V(G_t) satisfy running intersection (for each vertex its occurrences form a connected subtree);
(ii) every graph edge belongs to some G_t;
(iii) for each tree edge st, the overlap X=V(G_s) intersect V(G_t) has size at most two;
(iv) each G_t admits a proper k-colouring realizing every *properly feasible* equality pattern on X (one pattern for |X|<=1, two patterns for |X|=2 if the pair is nonadjacent; only inequality if adjacent).

Then G is k-colourable.

**Proof.** Root T. Colour root arbitrarily. For any child t of coloured parent s, the prescribed colours on the overlap X define an equality pattern; hypothesis (iv) on G_t gives a colouring with that pattern. Permute k colour names so its overlap colours match the parent's exact colours (injective on the distinct classes); combine. Running intersection makes already coloured and new vertices overlap only on X. Edges live in bags, so after induction all edges are properly coloured.

**Importantly:** this theorem is for *abstract graph covers* with explicitly stated running intersection; it does not assert every biplanar graph has such a cover. It formalizes the *positive* counterpart of the lower team's multi-terminal/cyclic research and shows why tree-like decomposition cannot alone explain a 10-chromatic witness when the bag relations are full. It does not reduce 12, and its essence is standard tree-decomposition gluing (novelty not claimed).

**Counterexample to dropping (iv):** let one bag be a path a-x-b, whose proper 2-colourings force a=b. Let the other bag be a path a-y-z-b of length three, whose proper 2-colourings force a!=b. The two bags share exactly {a,b}, are otherwise disjoint, and each is bipartite. Their union is a 5-cycle, not 2-colourable. Both bags are planar and the union is planar. Thus independently 2-colourable bags on a tree edge need not glue when the separator's allowed signatures disagree.

## 6. New geometric cut target with rigorous quantifier

If a hypothetical 12-critical biplanar G admits a tree decomposition with adhesive sets of size at most two and every bag-induced graph is 11-colourable with all locally proper two-terminal patterns realisable, the tree-gluing lemma gives an 11-colouring, contradiction. Therefore **at least one** of these hypotheses must fail in every 12-critical biplanar graph. This is a precise exclusion certificate for modules, but no existence theorem forces such a decomposition.

The most useful next mathematical question is therefore not an arbitrary terminal-pair lemma, which is false, but:

> Can two-layer geometry force a bounded-separator decomposition with *globally full feasible interface signatures* after replacing a finite set of exceptional bags, or force an unavoidable bag that is reducible for every external signature?

Agent C's six-way relay (32/141) demonstrates nontrivial six-terminal restrictions; they cannot be compressed into independent pairwise conditions. Agent C's quiet two-terminal witness-equivalence cautions against demanding universal equality/inequality across geometrically quiet ports: such a nine-colour constraint could already produce a ten-colour witness. These are controls, not an all-order proof.

## Conclusions and status

- **PROVED:** exact tree-gluing lemma and independent-set/extension facts above, with explicit quantifiers.
- **NEGATIVE CONTROL:** pairwise independent boundary repeats do not imply global compatibility, even for planar graphs.
- **NOT PROVED:** an unavoidable tree-of-modules decomposition, all-bag interface fullness, any new universal k<=11 colouring, any alpha<=3 extension of Szeider.
- **SHARE:** upper agents 1–3 can use the tree-gluing lemma as a conditional reduction; lower agents A–D can seek cyclic/high-order signatures precisely because tree gluing eliminates *purely tree-shaped full-signature* obstructions.

## 7. Exact two-separator signature dichotomy (proved)

Let G=G_1 union G_2 with V(G_1) intersect V(G_2)={a,b}, no edge connecting private vertices on opposite sides, and all edges covered by the two sides. Suppose each G_i is k-colourable and a,b are **nonadjacent**. For each side define S_i subset {=,!=} as the equality patterns of a,b realized by proper k-colourings of G_i. Then G is k-colourable if and only if S_1 intersect S_2 is nonempty.

Proof: restriction of a global colouring supplies a common pattern. Conversely choose colourings with the same pattern, permute k colour labels on G_2 so that its endpoint colours agree exactly with G_1, and combine. The hypotheses ensure every edge remains properly coloured. Hence if chi(G)>k while both sides are k-colourable, then necessarily, up to exchanging sides, S_1={=}, S_2={!=}. In particular an alleged minimal non-k-colourable graph with a separating pair cannot have a side which realizes **both** endpoint relations under k-colouring. This does not assume that the resulting graph remains biplanar when identifying ports.

For adjacent a,b, only the inequality state is proper, and two k-colourable sides automatically glue, so a minimal non-k-colourable graph has no separating adjacent pair with the two sides proper. For nonadjacent a,b, an inequality-forcing side and an equality-forcing side are the *only* possibility. This is a sharp structural obstruction for two-terminal decomposition. The two paths in the preceding negative control certify sharpness at k=2. The lemma is standard colour-signature reasoning; novelty is not asserted.

**Earth–Moon application (conditional):** in a hypothetical 12-critical biplanar G, each side in a genuine 2-separation is an induced proper subgraph and is 11-colourable. Thus every separating nonadjacent pair must have one side universally equality-forcing and the other universally inequality-forcing for 11-colourings; an adjacent separating pair is impossible. If either side has both signatures, G would be 11-colourable. This does not yet eliminate two-separators because signature-forcing gadgets can exist in planar graphs; the research task is to exploit both planar layers to exclude one or both forcing signatures in an actual 12-critical structure.
