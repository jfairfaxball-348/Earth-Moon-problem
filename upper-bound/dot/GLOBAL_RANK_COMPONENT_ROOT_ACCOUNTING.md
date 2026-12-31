# Global rank-component root accounting on original vertices

31 Dec 2026, 03:13 UK. Direct attempt at the global unavoidability obligation, following GLOBAL_VACANCY_STATE_CONSERVATION. No universal proof. This is not a new local reducible configuration.

## Quantified obligation

Take arbitrary vertex-minimal edge-maximal biplanar G with chi(G)=12 and completely arbitrary high-induced H. Write d(v)>=11, D=sum(12-d(v))>=24. The aim is to allocate all low-root deficits over the ORIGINAL vertices (avoiding multiplicity of deletion colorings), and turn that allocation into unavoidable existing rank/weak-degeneracy/degree-list repairs. We can make the original-vertex allocation exact; its translation into valid colouring moves remains a gap.

Use the unmarked integer potential z and any optimal integral root-flow from DISCRETE_RANK_FLOW_DUAL_TARGETS.md. In particular

    A(v)=2 O2(v)+O1(v)+E(v) <=11,
    alpha(v)=11-A(v) >=0,

where O1 counts neighbors one level higher, O2 counts those >=2 levels higher, E counts same-level neighbors; I1,I2 denote the corresponding lower counts. The optimal flow uses strictly increasing arcs, every gap>=2 upward arc, and optionally gap1 upward arcs. All high demand is met; every degree11 root is used with divergence1 or unused with divergence0. All unused roots lie at level0, which consists only of degree11 vertices with alpha=0. Define u(v)=1 at unused roots and 0 elsewhere. Thus div(v)=12-d(v)-u(v), and sum u(v)=D.

## 1. A canonical original-vertex orientation

Let K be the spanning graph of edges whose endpoints differ by exactly one level. Orient each such edge UP if the optimal flow uses it, DOWN if not. Let p(v),t(v) count respectively the used gap1 upward and used gap1 incoming arcs at v. Then optimal flow divergence is

    O2+p - I2-t = 12-d-u
      = 1+alpha+O2-I1-I2-u.

Canceling the jump arcs gives

    out_K(v)=p+(I1-t)=1+alpha(v)-u(v).       (1)

This equality is on original vertices, with no colouring-state multiplicities and no bound on H or graph order. In particular every tight vertex has exactly one outgoing K-edge, except every unused root is a sink. Every slack vertex has outdegree 1+alpha>=2. K is bipartite by parity of its integer level. The induced tight part of K is a forest, as shown in the earlier rank construction.

## 2. Each rank component contains unused root budget, not only globally

For each connected component C of K (including isolated vertices), define

    D_C=|C|+sum_{v in C}alpha(v)-e_K(C).

Summing (1) over the component gives the exact equality

    D_C=sum_{v in C}u(v).                   (2)

Moreover D_C>=1. Indeed increasing all z on C by one is allowed; the change of Psi is sum(1+alpha) over C minus the number of internal gap1 edges. For an internal equal-level edge the two individual changes are both zero, for a gap>=2 edge the two individual changes cancel, for a gap1 edge the individual raises increase total penalty by1 but the joint raise does not; hence the change is exactly D_C. If it were negative this contradicts minimum Psi; if zero it contradicts the maximum-sum tie-break. Consequently EVERY component contains an unused degree11 root. In particular K has at most D components, including when G has arbitrarily many high vertices and levels. This is considerably stronger than the mere existence of a nonempty minimum tier.

Writing c for the number of components and mu=e_K-|V|+c for total cycle rank yields the global conservation identity

    D = c + sum_v alpha(v) - mu.            (3)

For an individual component, D_C<=1+sum_C alpha by connectedness. A completely forward-tight component is necessarily a tree and contains exactly ONE unused root, with every edge directed toward that root (connected tree; all other vertices have outdegree1).

These statements are independent of BK.

## 3. Exact dichotomy at EVERY unused root

Fix an unused root r. Let P(r) be all vertices from which a directed path of K reaches r, including r itself. If no member of P(r) is slack, then each v in P(r)-r has one outgoing edge, which must be within P(r); r has none. No outside edge points into P(r) by its definition, and no edge points out. It follows that P(r) is the ENTIRE connected component of r in K. It is a completely tight tree with r its only unused root.

Otherwise choose a path from a slack vertex to r and retain the suffix starting at its last slack vertex. All subsequent vertices are tight. Because each tight vertex has at most one outgoing edge, different roots reached in this way necessarily use different initial outgoing edges of slack vertices. Thus:

- each unused root is either the unique root of an all-tight K tree or is reachable from slack along a directed path whose interior is all tight;
- all roots of the second kind can be allocated to distinct outgoing slack arcs simultaneously, using at most 1+alpha(v) arcs at each slack vertex.

This provides a precise global original-vertex reachability decomposition without the false uniform-state-marginal assumption. It also quantifies exactly which root components would have to support the remaining exchange proof.

## 4. Why this did NOT prove unavoidability of a colour repair

The slack capacities in (1)--(3) are rank slacks, NOT original degree>=13 excesses. At a positive-level degree12 vertex, downward neighbors can make A small and alpha large. Nor does a directed K path automatically encode a valid recolouring: it may include both upward used arcs and downward unused arcs, whereas weak-degeneracy saves require the appropriate donor order and list relations. Even an all-tight tree in K may have many same-level edges or jump edges outside K; it is not a tree component of G. Its tree orientation alone therefore does not provide a degree-choosable induced deletion region. We cannot charge the roots to the original high-degree excess, or equate this new original-vertex allocation with legitimate vacancy-state moves.

The direct all-order goal remains open. This cycle's other proposed global route, reducing every high star by a semantic degree-12 BK gadget, was ruled out under the owner's BK premise in GLOBAL_BK_HIGH_STAR_REDUCTION_BARRIER. Neither conclusion narrows the universal bound. Do NOT refine either allocation or gadget in isolation; only pursue it further if actual criticality and the two-page topology can force a previously established repair in the tight-tree/slack-path dichotomy, or change route.
