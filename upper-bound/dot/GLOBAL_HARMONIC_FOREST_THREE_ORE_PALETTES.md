# Exact boundary harmonic forest + three sparse 4-critical palettes

1 January 2027, 10:28 UK. **Universal upper bound remains 12.** Change direction from low-root separators or vacancy reachability to an actual global arbitrary-degree partition. The quota vector uses the critical-density boundary exactly, rather than a bounded-order reduction. It yields all-order sparsity, matching structure and contact capacity for EVERY obstruction in the three 3-colour palettes. No BK or no-low-K8.

## 1. Four harmonic quotas, one honest forest

For arbitrary biplanar G use positive harmonic weights c_v satisfying L(v)=sum c_u/(c_u+c_v)<6 (repo CANONICAL_WEIGHT_SOURCES, from hereditary e(X)<6|X|). Symmetric edge weight w_uv=c_uc_v/(c_u+c_v). Assign ALL original vertices (including H) to four parts with quotas
    q_0=1, q_1=q_2=q_3=5/3, sum q_i=6.
Minimize sum_i [sum_{uv internal i} w_uv - q_i sum_{v in i} c_v].
As in HARMONIC_WEIGHTED_PALETTE_BOUND, every vertex's own normalized excess is <= every other and strictly negative because their sum L(v)-6<0. Thus every induced nonempty subset Q in part i has e(Q)<q_i|Q| by summing normalized loads on internal edges.

Part0 is a FOREST (a cycle would violate e(Q)<|Q|), hence 2-colourable. Each other part has mad<10/3, degeneracy<=3 using lowest weight vertex in each subgraph. Need them ALL 3-colourable for 11. In an arbitrary assumed counterexample, at least one of these three parts fails. We now avoid enumeration of any witness order.

For S in one 3-palette put p(S)=5|S|-3e(S), positive integer for every nonempty S. Any induced vertex-minimal non3-colourable witness F has χ=4; choose a spanning edge-critical subgraph. By Kostochka–Yancey density (https://arxiv.org/abs/1209.1173), p(F)<=2. In fact F itself edge-critical: removing any surviving unnecessary edge would raise p by3, contradict that bound. Thus p(F) in {1,2}; if p=2 it is 4-Ore by KY equality classification (https://kostochk.web.illinois.edu/docs/submit/cca18y.pdf; also stated as Theorem 1.12 in https://arxiv.org/pdf/2012.01503). **No bound on witness order is assumed.**

By Moore & Smith-Roberge, A density bound for triangle-free 4-critical graphs, arXiv:2012.01503v3 Theorems1.6,1.13, triangle-free 4-critical F must have p<=-2, impossible. So every actual witness contains a triangle. Stronger: if p(F)=1 then it has >=2 vertex-disjoint triangles: with one triangle packing unit the adjusted potential p-T_3=0, but their equality at0 requires 4-Ore and T_3=2, contradictory. If p(F)=1 and T_3=2, it belongs to their family B (T8 plus Ore compositions preserving the two-triangle packing; W5 has p0=0, not1). In p=2 case K4 or any 4-Ore. Those are primary paper inputs, not proof of 11-colourability.

## 2. Proper-subset potential gap WITHOUT an order bound

For any one witness F and any nonempty proper I subset V(F), colour F[I] with 3 colours by criticality. Contract its nonempty colour classes to at most three terminals and complete the terminals to a clique. Quotient is non3-colourable: any proper 3-colouring of it lifts by permuting the used colours on I. Choose a 4-critical subgraph K of quotient. It contains at least one terminal (otherwise lies in 3-colourable F-I) and at least one outside vertex (<=3 terminals). Let Z be the terminals used, U=I union (V(K)-Z) back in original F, strictly larger than I.

Each edge of K not internal to Z corresponds to at least one distinct original edge in F[U] outside F[I]. Therefore
    p(F[U]) <= p(F[I])+p(K)-[5|Z|-3e(K[Z])]
             <= p(F[I])+2-5 = p(F[I])-3.
The bracket is >=5 for 1,2,3 vertices, regardless of which terminal edges K uses. Since original host has p(U)>0, **p(I)>=4** for every such I. If p(F)=2 and p(I)=4, the inequality makes p(U)<=1; impossible if U=F, and impossible if U proper by the same gap >=4. Thus **proper nonempty I in a p=2 witness has p(I)>=5**. All p's for U and I refer to the original induced edges, not an unjustified quotient embedding.

## 3. Exact global witness packing: disjoint and matching, with strong exterior capacity

In a fixed 3-palette, two distinct induced vertex-minimal witnesses F,J cannot contain one another. If intersect, proper common set I has p(I)>=4, whereas
    p(F union J)=p(F)+p(J)-p(I)-3 e(F-J,J-F)<=0,
contradicts positive host potential. Hence ALL witnesses vertex-disjoint, independent of their orders or how many there are.

For disjoint witnesses, an inter-witness edge consumes 3 units of potential; it can therefore occur ONLY between two witnesses both of p=2, and at most one such edge. A connected family of three witnesses would consume >=6 units for their connecting edges out of combined potential <=6, impossible. Thus the graph on witnesses with an edge for each original edge between them is a MATCHING: all p=1 witnesses isolated; p=2 witnesses either isolated or paired by one edge. Define a witness cluster as a single witness or such a pair. Clusters anticomplete, with potential 1 or 2 (paired cluster has p=1).

For every original v outside the entire witness union in this palette, consider ALL clusters C it touches (positive number of contacts k_C). Apply positivity to {v} union these clusters:
    sum_C (3 k_C-p(C)) <=4.
This is an exact simultaneous integer capacity. Every cluster contacted by v costs at least 1; at most four clusters and at most four original contacts total. A p=1 cluster has <=1 contact and costs2. A p=2 isolated witness may receive two contacts but then consumes entire budget4, no contact to any other cluster. More generally for any outside nonempty set X and chosen witness clusters,
    sum_C (3 e(X,C)-p(C)) <= p(X)-1.
This is an arbitrary-order capacity, not per-witness independent counting; applies to all palette bad witnesses together.

A sufficient remaining global operation is select ONE representative from EVERY witness (can choose independent representatives WITHIN each palette, due only a matching of inter-witness edges), then restore them in two-colour forest palette compatibly or perform a multi-palette exchange. Removing one from every witness leaves all three palettes 3-colourable because their ALL minimal non-3-colourable induced subgraphs are met. No further unknown finite witness type beyond the sharp potential range; witness orders can be unbounded.

## 4. Strong residual normalised load and targeted marks

At harmonic potential minimum define delta(v)=q_i-L_i(v)>0 for assigned palette. This is maximum of the four deficits whose sum is 6-L(v). Therefore delta(v)>m_v/8 if harmonic weights adapted with L(v)<6-m_v/2 by the earlier marking theorem. For any actual 4-critical witness F,
    sum_{v∈F} delta(v) + sum_{v∈F} L_{same palette outside F}(v)
       = (5/3)|F|-e(F) = p(F)/3 <=2/3.
So sum_F m_v < 8p(F)/3. Six integer marks at any specified vertex exclude it from ALL actual witnesses regardless order, three exclude p=1 witnesses. A witness triangle with two marks on each vertex is excluded. This does not imply a global supply to hit every triangle; harmonic marks limited by Euler slack.

At a minimum-weight vertex v of F, its >=3 internal witness neighbors of nonlower weight imply L_i(v)>=3/2, hence delta(v)<=1/6 (and its witness degree necessarily3 since load<5/3). Every alternative palette excess is >=own excess, and total deficit positive, so
    L_0(v)<1+3delta(v)<=3/2.
In particular <=2 forest neighbours of nonlower weight. Forest itself has at most one nonlower-weight neighbour at each vertex because L_0<1; its weights along paths cannot have an internal weak local minimum with two nonlower neighbours. These are exact constraints but forest insertion of v can still create an odd cycle, or candidates in DIFFERENT palettes may conflict. For any witness total delta<=2/3, so arbitrarily large witnesses have almost all vertex deficits small; this suggests a route to simultaneous representative selection but does not supply it yet (arbitrary weight ratios).

## 5. Universal limit and next attack

This different 2+3+3+3 quota is at EXACT critical-density boundary. Instead of bounding local witness order, we obtained a structural matching of all actual sparse critical witnesses in each palette, an outside incidence budget, a mandatory triangle, and explicit normalised-load constraints. Work on the arbitrary-number simultaneous move: choose one representative per witness, handle interactions across three parts and the forest's parity constraints, or find another global perturbation eliminating all bad witnesses. Do not infer a globally independent representative set merely from within-palette matching or bounded upward degree (stars can obstruct such transversals). Nor does a forest with two contacts automatically accept a 2-colour insertion. The global simultaneous repair remains open. Upper bound remains12.

## 6. Split the forest quota into TWO independent palettes; exact swap capacity at a shared singleton port

An alternative (and possibly more useful for simultaneous exchange) is FIVE palettes of quotas
    q_a=q_b=1/2, q_1=q_2=q_3=5/3.
They still sum to6; both half-quota parts I_a,I_b are independent because even a single induced edge would violate e(Q)<|Q|/2. All three 3-colour palettes have EXACTLY the same witness conclusions of Sections2-3, irrespective of order. This is an actual 1+1+3+3+3 model of the same 11 target with no need to assign parity flips to pre-existing forest components.

Every vertex w in a singleton palette I has own load0 and deficit1/2. For any bad 3-colour palette J, its normalised contact load satisfies L_J(w)>=7/6 from optimality. The cross singleton load >=0 is unconstrained beyond global sum<6. For v in J write delta_v=5/3-L_J(v). If v in a witness is a minimum-weight witness vertex, delta_v<=1/6 as before; any other selected low-deficit representative with delta_v<=1/6 works. It has at least one neighbour in EACH singleton palette, since L_I(v)>=1/2-delta_v>0. In particular a direct move without removing neighbours cannot solve; this explains why simply targeting representative to a spare palette at weighted optimum fails.

Suppose v has exactly ONE neighbour w in a singleton palette I. Swapping v into I and w into J preserves independence of I. Weighted potential change is exact sum of single move costs minus twice the cross-edge weight. As L_I(v)=c_w/(c_v+c_w), w(I-own)=0, we get
    0 <= c_v(delta_v-1/2) + c_w(L_J(w)-7/6) - w(vw).
Equivalently
    L_J(w) >= 7/6 + (c_v/c_w)(1/2-delta_v) + c_v/(c_v+c_w).
**If c_v>=c_w and delta_v<=1/6, then L_J(w)>=2.**
Thus a singleton vertex w CANNOT serve as unique nonheavier singleton neighbour for low-deficit representatives from ALL THREE different 3-colour palettes: their three required loads would sum to at least6, contradict L(w)<6. This is an actual simultaneous cross-palette capacity on the same outside vertex, not adding independently feasible swaps.

More generally fix one J and one I, any independent representative set X subset J, Y=N(X)∩I (independent, all cross contacts to I included). Simultaneously swap X,Y. Exact inequality after subtracting cross edges gives
    sum_{w∈Y} c_w (L_J(w)-7/6)
        >= sum_{v∈X} c_v(1/2-delta_v) + w(E(X,Y)).
All original contact edges charged once, same Y vertex cannot pay separately for each representative. In the other direction, select independent representative sets X_i in each of the three 3-colour palettes (possible within any one by disjoint/matching witnesses). Cycle their assigned palette labels in each of the two nontrivial cyclic permutations; all cross-representative edges remain cross, correcting single-move overcounts. Summing the two inequalities,
    2 w(all edges between distinct X_i) < 5 sum_{v in union X_i} c_v delta_v.
Reason sum all four alternative single-move costs of v is c_v((L(v)-6)+5delta_v)<5c_vdelta_v; only two are used and costs nonnegative. This is a SINGLE cross-contact budget across the three palettes, valid for arbitrary numbers of witnesses. Bounded ratio can imply sparsity; no uniform weight ratio is known.

Five-part marking bound becomes sum_{v∈F}m_v<10p(F)/3 (assigned delta>m_v/10), so 7 marks at one vertex exclude all potential1/2 witnesses containing it, 4 exclude potential1. No globally supplied transversal of marked vertices is claimed.

Remaining all-size move in five-part form: select representatives from every actual witness; choose one of the two singleton palettes for each, transfer their original singleton neighbours back into regular palettes compatibly (or other recolouring). The unique-neighbour capacity is strongest where reps have one contact and are nonlighter, but arbitrary multi-contact/heavy singleton neighbors and later critical obstructions remain. No proof that weighted min partition can be repaired, and no claim that a swap necessarily leaves its 3-colour palette colourable.
