# Exact signed-XOR model for all Gallai components under one color pair

30 Dec 2026, 15:29 UTC. Substantial strengthening of KEMPE_PORT_FOREST_SINGLE_REPAIR: that theorem characterized initially BAD components. Here also characterize exactly when an initially GOOD component becomes bad. Thus simultaneous fixed-pair Kempe repair of an arbitrary root forest reduces to a finite-label signed-XOR clause system, with no search over graph orders and no approximation to actual list colorability.

## Setting and fixed information

U properly q-colored, C connected component of lower tier, d_C(v)+d_U(v)<=q. The free Boolean variables x_K select swaps of fixed colors a,b on the connected (a,b)-Kempe components of U. If any degree inequality strict or C non-Gallai, C ALWAYS extends (degree-list theorem). Use tight Gallai otherwise, including singleton.

For each c other than a,b, availability indicator l_c(v) is unchanged by all swaps. If any such color is repeated among upper neighbors of a v, there is a surplus list forever, so C ALWAYS extends. Otherwise seek its unique binary block vector p_c satisfying M p_c=l_c, M the vertex/block incidence matrix. If any such vector fails to exist, C ALWAYS extends: any bad assignment would have precisely that block representation.

For each block B compute its residual capacity

    k_B = chi(B)-1 - sum_{c != a,b} p_c(B).

If any k_B not in {0,1,2}, C ALWAYS extends (remaining colors cannot fill required block palette size). For each v let m_v be count of upper neighbors colored either a or b. This count is invariant under swaps. If m_v>2, C ALWAYS extends due unavoidable repetition. Otherwise a bad assignment must have 2-m_v available colors among the pair, so require

    sum_{B incident v} k_B = 2-m_v.

If this fails, C ALWAYS extends. For singleton, incidence matrix has no columns and this machinery reduces directly to requiring all q upper colors distinct; the pair count then m_v=2 in any possible bad case.

## Residual pair system

Assume these fixed checks pass. Let J have a node for each block with k_B=1, carrying a binary variable y_B specifying its chosen label from {a,b}. Let h(w)=0 if the original anchor w has label a, 1 if b; under swaps its label bit is h(w) XOR x_{K(w)}. For each v:

- m_v=2: both labels forbidden in a bad assignment, no incident positive k_B allowed by sum check. The two anchors w,z must have opposite final color, i.e.

      x_{K(w)} XOR x_{K(z)} = 1 XOR h(w) XOR h(z).

- m_v=1: exactly one available label, so exactly one incident k_B=1 block B. Its chosen label must be opposite the sole anchor w:

      y_B XOR x_{K(w)} = 1 XOR h(w).

  This v is a port of B.
- m_v=0: both labels available. Either one incident block has k_B=2 (fixed both, no constraint), or exactly two k_B=1 blocks B,D meet at v, and

      y_B XOR y_D = 1.

  Add edge B-D to J, oriented arbitrarily for parity propagation.

The graph J is a forest: each edge comes from a cut vertex at which exactly two k_B=1 blocks occur, so contracting these degree-two cut nodes in the block-cut tree preserves acyclicity. Each J-component has a port: otherwise all vertices of every constituent block pair with distinct other blocks, forcing min degree>=2 in finite forest. Assign any root parity and propagate alternation along J. Through any port y_B is determined by one Kempe bit plus constant. Hence each J-component eliminates all its y_B variables against the first port, producing pairwise signed XOR equations among actual Kempe bits (one equation per additional port). Add the direct m_v=2 equations. Simplify self-equations: x XOR x=0 always; x XOR x=1 impossible.

## Exact theorem

For any swap subset, C is uncolorable **if and only if** all the resulting signed XOR equations hold (provided fixed checks passed).

Necessity follows from exact block palette characterization, with unique fixed other-color indicators and remaining labels as above. For sufficiency the equations let us reconstruct all k1 choices along J from port bits; k0/k2 use neither/both. At every v pair availability is then correct and disjoint, and fixed other-color membership already equals their actual lists. Cardinalities of all block palettes are r_B by construction. Upper anchors remain rainbow by fixed checks and m_v=2 equations. Thus these are exactly a bad degree-list assignment and C uncolorable. No dependence on whether original swap-bit-zero assignment colors C.

If the equation system has a parity contradiction (including contradictory cycles), C never becomes bad. If it has no nontrivial equations and all fixed checks passed, C stays bad for every swap. Otherwise, C is good if **at least one of its signed XOR equations fails**. A global proper extension of U across this entire tier is therefore the conjunction, over potentially bad C, of these clauses: each clause is a disjunction of violations of pairwise XOR equations. This is an exact signed-edge-cut CSP. Each variable remains an actual Kempe component swap in U and every satisfying assignment gives a genuine proper q-coloring of U plus the tier by degree-list extension.

For an initially bad C all equations hold at bits=0, so simplified constants are zero. Its clause is precisely a disjunction of cut edges as in the earlier port-forest theorem. For an initially good C at least one equation fails at bits=0 (or C always extends).

## Probability and conditional peeling

A consistent bad XOR system on m involved variables with rank r (over GF(2)) has exactly 2^(m-r) solutions; uniform independent swaps make C bad with probability 2^-r. This is an exact probability, unlike the previous estimates. Conditioning any subset of bits leaves either contradiction or a signed XOR system on remaining bits, so exact conditional probabilities follow by union-find with parity. Uniform over all assignments of fixed bits, the worst bad probability is 2^-r_free (rank of restricted coefficient rows on free variables; consistency may reduce to zero). This enables weighted capacity/peeling or union bounds on batches of Kempe variables, not only entire upper connected-component permutations.

For an initially bad component, any satisfying repair of the global CSP crosses at least one of its equality edges; no guarantee other components remain good. If global CSP unsatisfiable for particular pair/coloring, this is only a specific pair repair barrier, NOT graph noncolorability. Search over other pairs or recolorings is still needed.

Universal upper bound remains12. Next: independently replay exact general signed-XOR model including creation of new bad components, then test on existing rank-layer controls with actual proper upper coloring, not generic graph generation.
