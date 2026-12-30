# Zero-cost saturated pair exchanges lock Gallai block interfaces

30 Dec 2026. H arbitrary 4-colorable, all highs in four-palette T, high-free seven-palette S. At a global Lovasz Phi minimum with min #bad T components, everyone low in S has d_S<=7 and low T d_T<=4. No-low-K8 required to ensure S good and root-free T-bad. Extends LOVASZ_SINGLE_DEFECT_REPAIR from one-unit repair to zero-cost component transport.

Let C a bad T-low component, v in C, u saturated S neighbor (d_S=7). As proven, u is d12, pair switch v->S,u->T costs exactly0, and remains optimum. Since every vertex of C is a saturated d12 T-low, saturated opposite contacts at u form a clique; hence every saturated T-low neighbor of u other than v is adjacent v. In particular u has NO neighbor in ANY other bad T component. No existing defect other than C can be affected by the exchange.

After switch, each component K of C-v originally gains list surplus at every neighbor of v in K. If K is not attached to u, it stays good. If K is attached to u and some neighbor of v in K is NOT adjacent u, the new merged component has strict degree-list surplus and is good. Since S' still 7colorable by degree bound/Brooks, and all affected other T components were good, that would reduce the number of bad components, contradiction.

Thus for EACH component K of C-v, either u misses K completely or u meets EXACTLY N_C(v) intersect K (all these neighbors, no others). In particular if v is a noncut vertex of C, saturated blocker u either contacts ONLY v in C or is complete to N_C[v]. The new T-bad component D is precisely u plus the formerly good T-low components that u touches and the branches of C-v it touches (if any), with exact Gallai and saturated-degree conditions. If all contacts to C were only v, the defect transfers to a disjoint low component. This is actual pair movement, not a hypothetical list coloring assertion.

## Special case: isolated K5 obstruction

For C=K5, every saturated S blocker has either ONE or FIVE contacts to C. Five-contact blockers (call Q) form a clique, because they are common saturated opposite neighbors of any v in C. By no-low-K8, |Q|<=2. Their T-neighbors are EXACTLY C, as d_T(u)=5. For any u in Q and v in C the zero swap gives a new isolated K5 C'=C-v+u as the bad component. Old v becomes saturated S. Note C+Q is a low clique of order5..7, so there is a small reservoir of full blockers.

At any optimum, a saturated S vertex x with a single C contact w is adjacent to every u in Q (saturated opposite neighbors of w form clique). Rotating u in and v out yields:
- if w=v, x remains saturated (loses u, gains v to its S neighborhood) and now has sole C' contact u;
- if w!=v, x loses one S neighbor (u), gains none (v), hence becomes unsaturated (d_S6), although it now has 2 contacts in C' (w,u);
- old Q minus u remains saturated and complete C'; v joins that full-blocker clique.
Some previously unsaturated S vertices may become saturated, so this is NOT a monotonic potential proof without controlling new blockers.

The same reservoir argument can be applied at leaf private vertices of mixed Gallai components, with up to two additional low clique vertices if original clique size5; other branches may be pulled in. The exact locked-contact criterion holds without restriction on component size. Goal: use rotations to eliminate interactions among multiple bad components or bound stationary closed reservoirs by root/high/face incidence. For any pair of bad components C1,C2, NO saturated S vertex has contacts to both; only unsaturated blockers can generate batch collisions. Universal bound remains12.
