# Global Kempe defect transfer: affine cover and inequality-edge connectivity

30 Dec 2026, 15:32 UTC. Consequence of exact KEMPE_SIGNED_XOR_GLOBAL model. This is a global arbitrary-number-of-components necessary condition on an actual critical coloring, including arbitrary-length Kempe paths. No graph-order bound or assumption of independent roots.

Let G vertex-minimal non-11-colorable, X minimum rank root Gallai forest, U=G-X. Color G-x for some x in X; restrict to U. Exactly one X-component C0 is bad (the one containing x); every other component is good in that coloring. Fix colors a,b and use one independent swap bit per (a,b)-Kempe component of U. By the exact signed-XOR model, each potentially bad X-component C has a system E_C of pairwise XOR equations. C is bad iff all those equations hold. Components that never become bad can be discarded; C0's equations are all homogeneous (=0) because x_bits=0 is its initial bad assignment. Every initially good potentially bad C has at least one parity-one equation (otherwise its system would hold at all-zero). Inconsistent equations may be discarded as never bad. Simplify self-equations.

## 1. Single-component transfer capacity

For fixed pair, a single Kempe interchange at bit i can make an initially good C bad only if i is an endpoint of EVERY parity-one equation edge of C, and i is NOT incident to ANY nontrivial parity-zero equation edge of C. This is simply evaluation at the assignment with exactly bit i=1. In particular **each initially good C can pay for at most TWO distinct single-Kempe repairs** (pick any one of its parity-one edges; only the two endpoints could flip all required equations). If it has two distinct parity-one edges, at most one such bit exists unless repeated same unordered pair; if the two are disjoint none. Even when at most two, two may be excluded by homogeneous equations.

A single interchange fixes C0 iff its bit i is incident to a nontrivial equation edge in C0's equality graph. In bad G each such repair must create some other bad component. Thus for every pair, the number of distinct Kempe variables in nontrivial C0 equality edges is at most the sum of these explicit capacities over other C; there is an actual mapping from repairable variables to created defects. Bound holds irrespective of path lengths or component orders. If no equality edges C0 is robust to that pair and no such argument applies.

## 2. Arbitrary simultaneous swaps and signed-edge forest capacity

For each initially good potentially bad C choose ARBITRARILY ONE parity-one edge e_C in its XOR system (if no such constraints, ignore because it never becomes bad). Form an ordinary graph F on all Kempe variables using these selected edges, one per C. If there is an edge ij in the equality graph of C0 such that i,j lie in distinct connected components of F, set all bits constant on each F-component with different values on the two components containing i,j. Then:

- C0 becomes good since its equation x_i XOR x_j=0 fails;
- every previously good possible-bad C remains good because its selected equation x_{e_C.left} XOR x_{e_C.right}=1 fails (both endpoints in same F-component);
- every never-bad C remains good by definition.

This would color all of X, contradiction. Thus **for EVERY possible choice of one inequality edge per other component, every equality edge of C0 has both endpoints connected in F.** This is stronger than the single-interchange capacity count; it handles arbitrary many simultaneous swaps and imposes actual rank/connectivity coverage on the whole repair space. Equivalent cut form: any cut separating a C0 equality edge must cross ALL parity-one edges of at least one other potentially bad C (if not choose a noncrossing inequality edge per C and repair).

Let r0 be rank of C0's homogeneous equation system, i.e. number of nontrivial variables minus number of equality-graph components, including isolated variables in both counts. Since every equality row of C0 lies in span over GF(2) of selected F-edge rows whenever endpoints are connected, we have

    r0 <= rank(F) <= number of initially good potentially bad C.

In particular if a coloring/pair has r0 larger than that count, some simultaneous Kempe subset repairs the whole graph. Stronger sufficient criterion: find a choice of inequality edges whose selected graph does NOT span all equality edges of C0, even if its rank >=r0. It is a constrained graph-transversal problem (choose one edge from each given set). A useful cut check is to find one cut separating a C0 edge such that every good C has at least one inequality edge uncut. No claim such a cut always exists.

This is also an affine-subspace cover argument: each other bad system is a proper affine subspace avoiding origin, C0 homogeneous; a selected inequality equation is an affine hyperplane containing that bad set but avoiding origin, and simultaneous repair follows by taking their opposite kernels outside C0. In GF(2) the pairwise-variable form makes the necessary containment exactly graph connectivity.

## 3. Exact conditional probability sum

For any nontrivial equation edge ij of C0, choose independent random bits conditioned x_i XOR x_j=1, so C0 repaired automatically. For each other potentially bad C with consistent rank r_C system, conditional bad probability is:
- zero if its system implies x_i XOR x_j=0;
- 2^(1-r_C) if it implies x_i XOR x_j=1;
- 2^(-r_C) if pair parity is independent of its system.

These follow by affine solution counts; implication is connectivity/parity in signed equation graph. In actual critical G sum over other C of these conditional probabilities >=1 (union bound otherwise repairs). Can condition on several C0 equations simultaneously if choose any consistent parity conditions guaranteeing C0 good; rank counts still exact. This offers sharper global sufficient criteria than generic permutation probabilities, on arbitrary-length Kempe components.

## Status

These are precise, all-order necessary constraints on ONE fixed initial critical coloring and ONE color pair. Need show some critical coloring or pair violates them by biplanar geometry, rank tightness, or actual Gallai anchor constraints. They are not themselves a guarantee of a repair. In particular the selected graph criterion can fail in arbitrary signed-edge CSPs, and occurrence in biplanar G is the missing argument.

Independent replay of general XOR model (verify_kempe_signed_xor_global.js): 12,600 targeted synthetic Gallai interfaces, 260,218 actual subset/list checks, 11,306 initially good, 1294 initially bad, 701 good-to-bad cases, 1516 mixed outcomes, no discrepancies. This validates exact local modeling including transfers, not a graph-order coloring theorem. Universal upper bound remains12.
