# Signed path certificate for one-defect deletion avalanches

29 Dec 2026. An arbitrary-order algebraic criterion complementary to quotient bootstrap. No occurrence claim.

Let k=11, G any graph, and x a vertex of degree k. Force-delete x, then delete vertices v_1,...,v_m, each of current degree ≤k−1. Let S={x,v_1,...,v_m}. Given a k-coloring of G−S, lists on G[S] have sizes at least f(v)=k−d_G(v)+d_{G[S]}(v). Orient every edge of G[S] from earlier to later in this deletion order. Write a(v)=outdegree and b(v)=10−d_G(v)+#earlier neighbors for v≠x. Then a(x)=f(x), and a(v)≤f(v)−1 with slack b(v)≥0 for v≠x.

Define p(x)=1, p(v)=−sum_{u→v}p(u) in the DAG. If there is a terminal z with b(z)≥1 and p(z)≠0, then G[S] is f-choosable and hence the initial forced deletion is reducible. Need x to have a later neighbor, automatic from p(z)≠0.

Proof: use the graph polynomial P=product_{u→v}(X_u−X_v). Its monomial with exponent vector a corresponds to choosing all first terms. Seek exponent vector a−e_x+e_z. Any choice of second terms differs by a set of reversed edges with exactly one net unit from x to z and zero imbalance at every other vertex. Since the orientation is acyclic, such a subset is exactly one directed x-to-z path (flow decomposition, no cycles). The monomial coefficient is therefore the signed sum of directed paths, with weight (−1)^length, exactly p(z). Nonzero gives list-colorability by the Combinatorial Nullstellensatz because every target exponent is nonnegative and strictly below f. No bound on number of vertices or path lengths is used.

## Necessary cancellation in a minimum counterexample

For every degree-11 root, and every forced-root greedy deletion sequence, p must vanish at every deletion with current degree ≤9. This gives an exact polynomial-time test per order. It is stronger than inspecting the size of a deletion avalanche, but not a theorem that a useful order exists.

At an intermediate stage with deleted vertices D and p values, define q(v)=−sum_{u∈D∩N(v)}p(u) for every eligible (current degree ≤10) vertex. If two eligible vertices u,v are adjacent, deleting u then v makes v's current degree ≤9 and p(v)=q(v)−q(u). Hence a minimum counterexample forces q(u)=q(v) on every edge between eligible vertices. If an eligible vertex already has slack (current degree≤9), q=0 in its whole eligible connected component. This invariant holds at *every* reachable stage of *every* deletion order.

A degree-11 induced even cycle gives the standard non-Gallai certificate in this language; an odd cycle need not. A K12 shows why path cancellations matter: forced deletion cascades, but the alternating path sum to any slack vertex cancels. A graph can also have a one-vertex avalanche if the degree-11 root has no degree-11 neighbors, so some additional initiation (e.g. identification or forced low-low pair with a two-unit coefficient) is needed in that case.

Generalization target: force-delete two or more vertices, then greedily peel. Deficit/surplus exponents give a signed sum over acyclic integral unit-capacity flows rather than single paths. This may enable exact all-length transfer recurrences, but no universal nonvanishing claim is made.

## Fixed-control test

Using [signed_path_probe.py](signed_path_probe.py) on the four original Paper29 high-degree adversarial controls (data in [bootstrap_P29_controls.json](bootstrap_P29_controls.json)), force each original degree-11 root, try deterministic order and at most 50 seeded randomized eligible orders, and reconstruct signed coefficient/exponent inequalities independently. All 191/191 roots have a nonzero signed-path certificate, with between 4 and 9 vertices in the selected initial deletion prefix: adv_s11 40/40, adv_s17 38/38, m89c 58/58, m89d 55/55. This confirms the high-degree controls are susceptible to direct AT extension without identification; previous experiments already found weak-lemma covers, and they are known colorable. The two 492-vertex all-low controls have independent degree11 vertices, so the one-root initial deletion cannot start an ordinary greedy avalanche; degree-list bootstrap with pair grouping handles those instead. The proof's order-independent signed path sum is the significant point; fixed-control success does not establish critical occurrence.
