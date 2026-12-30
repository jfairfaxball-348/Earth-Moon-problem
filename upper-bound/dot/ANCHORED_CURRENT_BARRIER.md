# Anchored weight current pays negative-side barrier excess

30 Dec 2026, 02:00 UTC. Strengthens [CANONICAL_WEIGHT_SOURCES.md](CANONICAL_WEIGHT_SOURCES.md) without requiring weight separation of the terminal deletion region D and all exterior barrier vertices. Arbitrary order. Terminal one-pair quotient assumptions and notation from [BOOTSTRAP_DEFICIT_BARRIER.md](BOOTSTRAP_DEFICIT_BARRIER.md).

Assume D contains >=3 vertices, connected in both completed triangulation layers, satisfying anchored-weight coercivity (automatic when b=0; otherwise suffices D contains endpoints of all shared edges). Fix weights c=1 on D; solve anchored harmonic equilibrium L(v)=6−epsilon for every outside original v, as previously proved. Let U be all exterior vertices (including ports) with c_v<1. Write l_U for the number of ordinary original degree11 vertices in U, p_U for the number of degree11 ports in U, Q_U for sum(d_G(v)−12) over all high vertices in U. For this statement both original ports have degree11 or12; set p_11 to number of degree11 ports overall.

Current I(v,u)=(c_u−c_v)/(c_u+c_v) has net outward divergence 12−d_G(v)−2epsilon outside D. Since U is a strict lower sublevel, currents across its boundary are nonnegative. In particular the positive excess of all cut incidences to D over 1/2, including ports, satisfies

    2 sum_{v∈U} sum_{u∈D∩N(v)} (1/(1+c_v)−1/2)
        <= l_U+p_U−Q_U−2epsilon|U|.                 (A)

This is the aggregate bound missing from the earlier anchored treatment: low-weight high hubs cannot create unlimited excess because the entire negatively anchored region must pay it from surviving low-degree source mass. No assumption U is connected and no bound on its order.

For each exterior touching high h let k_h=d_D(h), r_h be number of touched layers, as in the barrier proof. Define T to be the high vertices outside U that touch D. Their individual high-side surplus is bounded by

    a_h = k_h/(1+c_h)−r_h <= (d(h)−11)/2−r_h.

Here c_h≥1. Retain the actual a_h (including negative values), not only its positive part. For high h in U use baseline k_h/2−r_h <= (d(h)−12)/2−1/2 whenever touched. Let h_U count touching high vertices of U. The two low ports have total D incidence at most 13−p_11 and together at least two layer contacts. Their baseline contribution is at most 4.5−p_11/2. Ordinary low boundary vertices do not contribute to I_B. Add (A), cancel Q_U against the baseline for U-touching highs, and note p_U≤p_11:

    I_B−r <= 4.5 + l_U/2 − h_U/2
                    + sum_{h∈T} a_h
                    − (Q_U−Q_{U,touch})/2 − epsilon|U|.  (B)

The old connected anchored weighted charge is

    W_R <= I_B−r−6+epsilon(n−|D|).

Choosing epsilon n<1/2, a sufficient strict contradiction is

    l_U − h_U + 2 sum_{h∈T} a_h − (Q_U−Q_{U,touch}) <= 2.  (C)

Thus, for example, if all touching highs above anchor satisfy a_h<=0 (automatic at original d=13; higher possible from actual ratios), at most TWO ordinary degree11 vertices BELOW the anchor suffice; the number of ordinary degree11 vertices AT OR ABOVE the anchor can be arbitrary. No condition is needed on high hub degrees BELOW anchor, and h_U itself helps, as does excess of noncontact high vertices below anchor. This is an exact global current-charge theorem, not a local list classification. It improves the old anchored formulation's need to prove all exterior above anchor, and replaces the unweighted condition l<=2 by the weaker condition on negatively anchored low sources under explicit high-side assumptions.

Unresolved: choose or grow a terminal deletion set so (C) must hold. In particular little is yet known about minimizing l_U by adjusting D, and high-side hubs with a_h>0 may still prevent closure. Do not conclude they are absent.
