# Maximum designated color class in degree-list coloring, and exact combined residual locks

30 Dec 2026. **Elementary all-order list-coloring lemma and application to H4 singleton-sink partition.** Catlin's ordinary maximum independent color class theorem is known (e.g. [Brooks' graph-coloring theorem and the independence number](https://www.sciencedirect.com/science/article/pii/0095895679900662)); the degree-list argument below is self-contained. A targeted random pilot of 41,798 small degree-list cases found no failure before finding this proof; not used as proof.

## 1. Degree-list maximum distinguished color class lemma

Let F be ANY finite graph with lists |L(v)|>=d_F(v), and assume at least one proper L-coloring exists. Fix a distinguished label c. Let E={v:c in L(v)}. There is a proper L-coloring whose c-class has size alpha(F[E]).

Proof. Choose proper L-coloring with largest c-class C. If |C|<alpha, take maximum independent I in F[E]. A=I−C and B=C−I are independent, |A|>|B|, and no A vertex adjacent to C intersect I. Consider bipartite graph A,B. Repeatedly delete a B vertex of degree0, or a B vertex of degree1 together with its sole remaining A neighbor. The strict surplus |A|>|B| persists (degree0 deletion improves, degree1 pair deletion preserves). At end nonempty A' remains, and every still-adjacent b in B' = N_C(A') has >=2 A' neighbors. Indeed earlier deleted B vertices cannot have a neighbor in final A', because they had degree<=1 when deleted and sole neighbor was deleted with them. Also |A'|>|B'|.

Give ALL A' label c, uncolor B'. For any b in B', at least two original neighbors are now c; among its list of size>=d_F(b), at most 1+(d_F(b)−2)=d_F(b)−1 labels are forbidden by all colored neighbors (and c itself is unavailable), so some NON-c list label is available. B' independent (subset of old c-class), hence can restore every b independently. New c-class size |C|−|B'|+|A'|>|C|, contradiction. QED. No maximum degree condition or uniform lists. In fact any proper coloring with nonmaximum c-class has this explicit augmenting recolor.

## 2. Exact four-palette components behind singleton defects

Use CONCENTRATE_DEFECTS_TWO_SINGLETONS H4 specialization: high-free A size7, B size3, C singleton label c, all original highs fixed in B,C. Minimize Phi then total bad components b, then b outside singleton, so all bad in C. A always proper7colorable. Hold A fixed.

At every Phi/min-b optimum with this same A, every bad low vertex has unique forbidden palette A; otherwise zero move into A repairs a bad component and cannot create any in A, contradiction. Therefore every bad vertex original d12 with exactly8 A-neighbors, and can switch at zero cost between the two smaller palettes. Each such switch transports exactly one bad component (by min b); all opposite-side low neighbors join the new bad component. All same-side low neighbors were already in old bad component. Thus by repeated switches the union of reachable marked bad vertices is closed under **combined B+C low adjacency** (not highs). Each connected component D of induced low B+C graph that hosts a bad vertex consists entirely of reachable bad vertices. This holds at arbitrary order; induction along any low path, without claiming one specific move sequence covers every vertex at once.

For any vertex of D, there is an optimum state where it is bad, hence original d12, d_A=8, full residual degree4. Switching it into other small palette gives new bad state, so all high neighbors in each of the two small palettes have distinct labels (necessary for bad degree-list component). High labels and A fixed, so its complete four-label residual list L_D(v) has size exactly d_D(v)=4−#original high neighbors. This establishes ordinary degree-list setup on D, regardless of its current B/C partition.

## 3. If D's actual four lists color, singleton concentration can remove all its defects at SAME Phi

Let E={v in D: c not forbidden by adjacent highs}. For any subset J of D put in singleton C (rest D in B), with all outside membership fixed, Phi difference from J=empty equals

    -2 [ |J| - e(D[J]) - e(J,H_c) ],

because r_B−r_C=2, all v in D have total residual degree4, and high membership fixed. This identity includes actual neighbor multiplicities to the fixed c-high set H_c. Maximizing bracket over all J gives exactly alpha(D[E]): removing a vertex with a high-c neighbor does not decrease bracket (loses one size, removes >=1 such edge and any internal edges), then removing endpoints of internal edges similarly does not decrease bracket until independent. Every independent eligible J realizes its cardinality. Hence existing global Phi minimum attains bracket alpha(D[E]).

If D is L_D-colorable, §1 gives proper coloring with its c-class a maximum independent eligible set. Put this c-class into C and all other D vertices into B, and retain their actual labels from coloring. New partition has EXACTLY SAME Phi (bracket alpha), and all D components now good, all other low components unaffected. Since D originally hosted >=1 bad component, strictly reduces b, contradiction. Thus EVERY combined residual low component hosting any singleton defect is itself ACTUALLY NON-LIST-COLORABLE (with fixed four high labels), and by degree-list characterization D is a Gallai tree with canonical bad lists.

In particular, because D total residual degree4, any clique K5 is an isolated all-low component; all other blocks clique<=4 or odd cycles, with high contacts at every degree-deficit vertex. This proves singleton concentration is an exact variational representation of the same true 4-list lock, not an artifact of an unsuitable split into 3+1. The large S side remains degree7-capped and all-order single insertion repair still applies to every chosen singleton defect.

## 4. Exactly ONE defect per TRUE combined bad component

**Strengthened theorem:** In the min-Phi/min-b partition in §2, each combined true bad D contributes exactly ONE bad smaller-palette component. In particular selecting one vertex from each singleton-sink defect really does select one from each distinct full residual Gallai component, not several representatives of one lock.

Proof. D non-list-colorable, connected, lists exact degrees. If it has a vertex v with some list color d!=c, color D−v from its original lists (strict surplus at its neighbors, each component has one), then give v d. In every such coloring the neighbors use every color of L_D(v) exactly once (if any missing, D colors); hence this is a list-labeling with precisely one bad edge, whose label is non-c. The c-class is independent.

The augmenting recolor proof of §1 remains valid on any such one-defect labeling with an independent c-class. If that class is smaller than maximum in D[E], perform its A',B' recolor. It creates no new bad edge: A' independent and removes all their old c-neighbors from c-class; B' independent and uses available non-c labels. Existing unique non-c conflict might disappear if its endpoint is recolored, which would give a proper list-coloring of D, impossible. Thus it persists, independent c-class strictly increases, and repetition terminates at alpha(D[E]). The unique conflict remains in the non-c palette B.

Now put c-class into C and all other vertices into B. Phi same by §3. C is properly colored; B actual labeling has only ONE bad edge, so at most one connected bad low component (any other component is properly colored by this labeling). Since D truly bad at least one. No other D' affected. Therefore if original D hosted >=2 bad small components this would decrease global b, contradiction.

Exceptional D with no available non-c label anywhere: since |L_D(v)|=d_D(v) and only possible label c, connected D is either K2 with L={c} at both ends or singleton with empty list. In K2 put both vertices in C; bracket |J|−e(J)=1=max eligible independence, and exactly one bad edge. Singleton with empty list sees all four fixed high labels, so choose it in C: |J|−e(J,H_c)=0=max eligible independence, and exactly one blocked singleton. Again min Phi and one bad.

Thus every true bad D contributes exactly one defect at min b. One can then concentrate all defects in C via §2 zero switches preserving b and A. True bad components D depend only on A and fixed high coloring, not the grouping B/C. This gives a concrete exact-one representative batch formulation for H4.

**Additional all-order corollary:** a connected degree-list graph with nonempty lists and no proper L-coloring, containing a non-c available label, has a one-monochromatic-edge labeling with maximum possible independent c-class and defect outside c. This is a constructive near-coloring counterpart to §1, independent of H4.

## 5. Outstanding

Need show simultaneous repair across actual Gallai components, or show their placement adjacent to high/low partition impossible. Exact one-defect normalization removes a potential multiplicity gap, but does not automatically yield compatible repair representatives or impose forest/two-port conditions. No universal upper bound improvement yet.
