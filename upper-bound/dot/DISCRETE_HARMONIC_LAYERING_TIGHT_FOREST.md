# Discrete harmonic layering: tight cross-level edges form a forest

30 Dec 2026 ~14:10 UTC. **New exact all-order rank structure with integer levels**, independent of original degrees/H. Instead of positive continuous harmonic weights and tiny ratio differences, use truncated total variation. No finite order enumeration or coloring model assumed. This is potentially a better substrate for rank-reserved odd-cycle/bad-palette elimination. Not yet universal 11-color theorem.

Assume hereditary e(G[X])<6|X| for all nonempty X (biplanar satisfies). For integer z_v>=0 define

    Psi(z)=sum_v (12−d(v)) z_v + sum_{uv} max(0, |z_u−z_v|−1).

Equivalently sum edge 2phi(z_u,z_v)−2sum_v(d(v)−6)z_v where phi=max(a,b)−1/2 if a!=b, phi=a if equal; convex piecewise linear extension phi=max((a+b)/2,a−1/2,b−1/2). Choose global INTEGER minimum, among minima MAXIMIZE sum z_v. Existence: let X_t={v:z_v>=t}. Then

    Psi(z)=sum_{t>=1} [12|X_t|−2e(X_t)] − #{edges with unequal z}.

Every nonempty level cut has positive integer deficit (at least 1), last term >=−m, so Psi>=max z−m. Thus finite minimizer set, tie max legitimate. Common downward translation would decrease Psi by total deficit>0, so min z=0 (unless graph empty).

## 1. Exact forward/backward counts

For vertex v let U2=#neighbors with z>=z_v+2, U1=#at z_v+1, E=#at z_v, L1=#at z_v−1 (omit negative).
Increasing z_v by1 changes Psi by

    12 − [2U2+U1+E].

Minimum plus max-sum tie means STRICT positive (zero increase would violate tie), so

    A(v):=2U2+U1+E <=11.                     (F)

If z_v>0, decreasing by1 changes Psi by

    [2U2+2U1+E+L1]−12 >=0.

Thus B(v):=2U2+2U1+E+L1 >=12 for positive levels. Every vertex has at most11 neighbors in its own or higher level; can order vertices decreasing z, ties arbitrary, to get p<=11. More strongly if it has exactly11 nonlower neighbors, U2=0 (since U2 counted twice), so ALL upper neighbors are same or adjacent NEXT level. Call any v with A(v)=11 forward-tight; actual 11-nonlower vertices are forward-tight with U2=0.

Write alpha=11−A>=0, beta=B−12>=0 at positive levels. Then adjacent-level degree U1+L1 = 1+alpha+beta for positive vertices. Sum_{v} A(v)=2e−a where a=#edges with level difference exactly1 (equal or gap>=2 edges each count2, adjacent-level count1). If D=12n−2e, then a=n−D+sum alpha. Thus many adjacent-level edges when density near Euler bound; explicit global slack.

## 2. Forward-tight adjacent-level graph is a forest

Increase z by1 SIMULTANEOUSLY on any subset S. Sum single-increment costs, correct internal adjacent-level edges: each such edge's two individual movements would total one extra unit relative simultaneous (phi correction 1/2), all other internal edges correction zero. Therefore

    Delta_up(S)=sum_{v∈S}(12−A(v)) − e_adj(S),

where e_adj edges of level difference exactly1 with both ends in S. (Direct from truncated variation as well.) If every v∈S forward-tight, this is |S|−e_adj(S). If induced graph of adjacent-level edges between forward-tight vertices contained a cycle, take its vertex set S, e_adj(S)>=|S|, nonpositive cost; negative contradicts min, zero contradicts max-sum tie. Hence **the ENTIRE cross-level adjacent-edge graph on forward-tight vertices is a FOREST**, irrespective of graph order or original degree. Equal-level edges may still be arbitrary; not claiming full tight subgraph forest. This is an actual acyclicity occurrence from universal density, rather than a conjecture on finite graphs.

Analogously simultaneously decrease positive-level S: Delta_down=sum(B(v)−12)−e_adj(S). In particular two positive-level backward-tight (B=12) vertices cannot be adjacent across levels: S pair yields −1. (Can also deduce general induced edge bound e_adj(S)<=sum beta.) A vertex with A=11 and B=12 has U1+L1=1, i.e. exactly one adjacent-level contact.

## 3. Rank reserves consequence

Choose proper s-colorable S maximizing exponential rank(z) weights (or sequential max sets). Each residual vertex sees ≥1 selected nonlower neighbor per label; thus <=11−s residual nonlower neighbors. With s9 residual 2-degenerate; any odd cycle at its minimum level has exactly11 original nonlower neighbors, 9 selected rank blockers, 2 cycle neighbors; **all these at same or next level, v forward-tight**. With s10 residual forest; any residual edge's lower-level endpoint similarly forward-tight. Critical tight transition edges across distinct levels lie within the actual forest if BOTH endpoints forward-tight.

This avoids continuous ratios and gives new forest structure to seek rank-critical vacancy exchanges. Do not assume higher anchors forward-tight automatically; that remains main gap. Can optimize prefixes by selected counts at each rank, then internal selected edge count at that prefix, before proceeding lower ranks, to allow same-rank singleton upper swaps with lower neighbors temporarily discarded (new next lemma). No proof that odd cycles eliminated. Universal bound remains12.

## Source/evidence status

Elementary self-contained discrete convex potential, unweighted Euler hypothesis only. Similar spirit to equitable orientations and harmonic load construction, no exhaustive novelty claim. Unlike continuous harmonic weights, this integer rank construction does NOT preserve exact normalized current or previously routed paths. Use its own A/B counts. Independent arithmetic replay of edge corrections planned if needed.
