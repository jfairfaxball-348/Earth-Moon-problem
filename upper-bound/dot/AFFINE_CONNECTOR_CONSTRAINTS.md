# Affine connector constraints from one-defect interpolation

30 Dec 2026, 00:24 UTC. A direct, unconditional extension of [GLOBAL_SEED_PAYMENT.md](GLOBAL_SEED_PAYMENT.md) and [SIGN_FREE_GLOBAL_PAYMENT.md](SIGN_FREE_GLOBAL_PAYMENT.md). This is important because it translates signed transfer **into actual list-coloring constraints** rather than requiring a bounded monomial of the entire interaction polynomial. It potentially bypasses the recently posted weighted permanent theorem and permits established correspondence-coloring structure to handle arbitrary-size networks. No universal occurrence yet.

## 1. Exact interpolation identity, with actual exterior lists

Use pairwise disjoint, anticomplete free regions D_i, each with one original degree-11 root x_i, internal homogeneous polynomial P_i, baseline a_i of total degree e(D_i), and signed endpoint coefficients p_i(v)=[P_i]_{a_i−e_{x_i}+e_v}. All the usual baseline caps hold, except the root exceeds its one-defect cap by one. Take arbitrary connectors B, with all region–connector edges recorded, and fix ANY proper 11-coloring of the exterior of A∪B (A=union regions). Let the actual remaining lists on A∪B be ℒ(v).

Put k_i(v)=#neighbors of v in B and

    T_i(v)=a_i(v)−[v=x_i]+k_i(v).

Suppose these are nonnegative and choose arbitrary S_v subset of ℒ(v) of exactly T_i(v)+1 colors. These sizes are available by the actual exterior-list lower bounds. Identify the eleven colors with distinct real numbers. Let the connector colors be Y_z. Define the polynomial in region variables

    Q_i(X;Y)=P_i(X) product_{vz, v∈D_i,z∈B}(X_v−Y_z).

For v let φ_v(f)=sum_{c in S_v} f(c)/product_{b∈S_v, b≠c}(c−b), and apply product functional Φ_i over all region coordinates.

**Exact identity:**

    Φ_i(Q_i(X;Y)) = C_i − L_i(Y),
    C_i = sum_{v∈D_i} p_i(v) * sum_{c∈S_v} c,
    L_i(Y) = sum_{z∈B} w_iz Y_z,
    w_iz = sum_{v∈D_i adjacent z} p_i(v).            (A)

Proof: the univariate Lagrange functional on x^j is 0 for j<T, is 1 for j=T, and is the sum of its list values for j=T+1. The last fact follows by reducing x^{T+1} modulo product_{c∈S}(x−c). The total degree in region variables of Q_i is at most sum T_i+1, because T_i has exactly one deficit. Therefore only exponent vectors T_i or T_i+e_v can survive the functional. The former has coefficient −L_i(Y) (one cross edge selects the connector term); the latter has coefficient p_i(v) (all cross edges select region variables). This proves (A) including its signs, without a highest-degree assumption on the coefficient at T_i alone.

In particular, if the connector variables are assigned actual allowed colors and C_i−L_i(Y)≠0, the defining evaluation sum is nonzero. At least one actual point in the product of S_v has Q_i≠0, i.e. colors the region properly including all edges to the assigned connectors. There is no need for a monomial of the graph polynomial of the complete patch that respects every cap. Because regions are anticomplete these choices can be made independently. Consequently:

**Affine constraint reduction.** It suffices to properly list-color G[B] while avoiding ONE affine equation L_i(Y)=C_i per free region. If a region has a nonzero transfer p_i(v) at a vertex with at least two choices of S_v (actual list size>T_i(v)+1), then changing just that subset changes C_i. For ANY prescribed connector coloring at least one choice of constant avoids equality, so this region imposes NO constraint. Likewise if L_i=0 but C_i≠0. This incorporates actual duplicate exterior colors, not just lower-bound list sizes. If L_i=C_i=0 for every choice, this test is inconclusive.

If T_i(root)<0, then the root has neither internal baseline nor connector degree and the transfer cannot yield a nonzero L_i; omit such useless region. A legitimate live nonzero L_i guarantees all required exponents are nonnegative.

For a singleton original degree-11 root, p=1 and the equation is sum of actual colors of its connector neighbors equals sum of the remaining list. With rationally independent color labels and a tight list, equality holds exactly when connectors exhaust each remaining color exactly once. Thus the affine constraint is the natural rainbow-lock condition, now composed globally.

## 2. Degree-feasible constraint systems and DP coloring

Every nontrivial live linear equation forbids at most ONE value for any support variable when all other support variables are fixed. Ordinary connectors have graph edges (same-color forbidden), also constraints of this form. Let s_z=#live region equations with z in their support. Original lists have at least

    |ℒ(z)| >= 1 + d_B(z)+k_z−t_z,
    k_z=e(z,A), t_z=d_G(z)−10.

If k_z>=t_z+s_z, greedy works (the ample-capacity criterion). The new useful regime is **one less contact**:

    k_z >= t_z+s_z−1.                                  (DF)

This guarantees lists of size at least the incidence degree in the complete affine-constraint hypergraph (unary constraints counted once). Prune unary equations by removing their at most one forbidden color. After pruning, the remaining degree-feasible system retains lists at least its remaining incidence degrees.

If all support sizes are now two, form a connector multigraph M by adding one edge for each binary region constraint to the original connector graph. Each binary affine constraint has a forbidden matching between its two lists, since either endpoint uniquely determines the other. This is exactly a valid DP cover of the multigraph (for parallel edges take a union of their matchings). By the established degree-DP theorem of Bernshteyn–Kostochka–Pron, a connected multigraph is degree-DP-colorable unless each block is tK_n or tC_n for some positive integer t. See primary account Schweser, [DP-Degree Colorable Hypergraphs](https://arxiv.org/abs/1808.01767), v3, theorem and introduction. Hence (DF) is sufficient when every residual component contains a non-GDP block, or has an actual strict surplus at one vertex (elementary greedy toward that vertex). This is unconditional with respect to both new WP and BK preprints. An isolated vertex is handled by requiring a remaining nonempty list.

Do NOT assume an arbitrary linear equation on three or more variables is a DP hyperedge: its forbidden full tuples need not be disjoint. Instead use the following elementary reduction.

**Shrink to an arbitrary-size binary core.** In a connected degree-feasible system after unary pruning, take nonempty core U such that every constraint meets U in at most two variables. Order the variables outside U by decreasing distance to U in the two-section graph of constraint supports (vertices adjacent when sharing a constraint). Each vertex colored has a constraint containing a closer, still uncolored variable. Thus at most degree−1 constraints are active, so a color is available. No fully colored constraint is violated. After these colors are fixed, shrink each constraint to its uncolored support in U; remove unary forbidden colors. The resulting binary constraint multigraph on U is degree-feasible, since each disappearing unary support removes at most one list color. If every component is DP-degree-colorable, or has a strict surplus, finish. This avoids needing general hypergraph DP theorems, and handles arbitrarily many original regions of arbitrarily large order.

## 3. Generic labels make binary constraints very special

Choose eleven rationally independent real numbers as labels (e.g. powers of a transcendental real), which is allowed because ordinary coloring only cares about equality. All p,w are integers. For a binary equation aY_u+bY_v=C with a,b nonzero, suppose two distinct forbidden pairs exist. They differ in both coordinates by uniqueness. In the free rational vector space on labels, subtracting them gives

    a(e_c−e_c') + b(e_d−e_d')=0.

Thus {c,c'}={d,d'} and |a|=|b|. If a=−b, multiple forbidden pairs must be diagonal, and C=0; then the constraint is ordinary inequality Y_u≠Y_v. If a=b, the only possible multiple forbidden pairs are the two swapped orders of one pair of distinct colors; there can be at most two forbidden pairs globally. If |a|≠|b|, at most one forbidden pair. This holds also after external/core shrinking, because constants depend on fixed real labels.

Consequently most signed two-port constraints are NOT arbitrary DP matchings. Binary full-size correspondence traps on lists of size>=3 can occur only through opposite equal weights and zero constant, i.e. ordinary inequality. A clean wheel with all ports on rim has negative endpoint weights; its two nonzero aggregate weights are same-sign so any binary trap has at most two pairs. To leverage this, in a 2-connected binary core with degree-size lists, prescribe any color at u and greedily color M−u except a chosen neighbor v (connected after deleting u). If the matching on uv does not forbid any color of v for that prescribed color, then v has a spare color even counting every other edge constraint; extend. In particular in a simple 2-connected degree-feasible core, an edge with an incomplete matching on a degree-size list resolves the core. This direct argument handles simple cliques of order>=4 with any same-sign binary region factor without requiring DP degree classification. For parallel edges, account separately for each matching: one missing forbidden value in any incident constraint is enough.

## 4. General arity: a necessary sumset inequality on nonseparating supports

Let a connected actual degree-feasible affine system be noncolorable. All lists are exactly their incidence degrees, or greedy toward a surplus vertex succeeds. Let e be one constraint of arity k>=3. Fix v∈e. Suppose each assignment of colors on e−v obeys all constraints supported inside e−v (e.g. there are no such constraints), and the induced two-section graph after deleting e−v is connected and contains v. Prescribe arbitrary colors on e−v; greedily color all remaining variables except v toward v. Every vertex colored has a later vertex in some support, so its incidence-degree list suffices. Since the whole system is noncolorable, at v every incident constraint must forbid a list color; in particular the affine equation e must have its unique forbidden value in the list of v for every choice on e−v.

For nonzero coefficients, the forbidden value set is an affine rescaling of a sumset of the other k−1 lists. Over reals, |A+B|>=|A|+|B|−1 (sort and walk the monotone boundary), yielding

    |ℒ(v)| >= 1 + sum_{u∈e−v} (|ℒ(u)|−1).       (S)

If the hypotheses apply at every v of e, sum (S): with k>=3, all lists on e must be singletons. Thus an arity>=3 live constraint with at least one degree>=2 variable cannot be nonseparating in all these senses in an actual noncolorable degree-feasible connector system. This is a genuinely arbitrary-size structural restriction; the connectivity / independence hypotheses need to be proved in an application, not assumed.

## 5. Checks and priority

Independently checked the interpolation identity with exact reduced rational arithmetic, enumerating actual evaluations and separately expanding the region graph polynomial for p. 16 connector assignments on a clean even 4-wheel with arbitrary nonuniform lists, including center contact, plus 86 random small acyclic internal profiles all agree. These checks concern the exact general identity, not graph-order exclusions. No universal upper-bound improvement yet. The next target is to force degree feasibility (DF) or a suitable subfamily via global stationary-region packing, and exploit the stronger affine constraints/criticality rather than just cancellation. The affine form constant allows actual color-exterior duplicates to HELP independently of the conservative coefficient methods. No generalized DP claim for linear hyperedges.
