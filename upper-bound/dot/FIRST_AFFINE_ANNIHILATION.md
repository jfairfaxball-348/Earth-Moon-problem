# First disappearance of an actual affine invariant in greedy/bootstrap absorption

30 Dec 2026. Unconditional algebra plus conditional BK for the high-K4 implication. Complements PARTIAL_PAYMENT_AFFINE_BOOTSTRAP, which now allows arbitrary free histories with inactive rows. Gives a **structural characterization of a cancellation step**, rather than assume nonzero transfer persists. All-order.

## 1. Greedy singleton annihilation = frozen closed-neighborhood lock

Let A be a partial-payment region with actual exterior invariant on H=G−A (weights w, common color sum s). Add a greedy singleton u of current degree d_H(u)<=10 to A. Profile coefficient at u extends as −w_u (singleton moment formula). On J=H−u, new exterior weights and class total are

    w'_z = w_z − w_u [z~u],    s'=s−w_u.

If original invariant nonzero but new exterior weights identically0, then s'=0 because J is proper colorable (empty case also forcing zero total). Thus w_u=s!=0, and

    w = s * indicator(N_H[u]).

In EVERY proper 11-coloring of H, each palette color therefore occurs exactly once in closed neighborhood N_H[u]. Summing weights forces |N_H[u]|=11, so d_H(u)=10, no strict slack. Since J coloring always extends u (degree10), **N_H(u) must be rainbow of all ten used colors in EVERY proper 11-coloring J**. Cancellation is a real frozen closed-neighbor configuration in smaller induced graph, not arbitrary linear cancellation.

Consequences:
* A profile with s=0 and nonzero exterior vector CANNOT disappear at a greedy singleton step (if s=0 then w_u=0 and w unchanged would have to be zero). It can acquire nonzero s' after deletion, of course; cannot assume it stays zero unless w_u=0.
* If two profiles are linearly independent as actual exterior weight vectors before a singleton, the map to descendant loses at most one dimension, its kernel on actual invariants lies in span of closed-neighborhood indicator. If old space rank>=2, at least one nonzero descendant survives.
* If H has 10-colorability, no cancellation possible since N_H[u] would use <=10 labels; more generally if any proper 11-coloring H fails closed rainbow, disappearance cannot happen.
* If any nonadjacent pair in N_H(u) can be identified in J=H−u via ANY biplanar quotient, minimality supplies proper coloring J with that pair same, contradicting the forced rainbow. Here quotient planarity may be easier than in original G, because region A already removed; no need restore A from a partially guessed assignment: the actual original invariant itself rules out that coloring of H.

## 2. High absorption in four-high K4 with S<=20

Assume G has four original highs K4, with global incidence surplus S=m+x=12−2b+y as in THREE_HIGH_SMALL_SURPLUS_NO_BOUNDARY. Suppose before absorbing first high h, a partial-payment free region A contains no high and admits nonzero actual exterior profile w on H. Greedy-delete h (d_H(h)<=10) into D=A+h. Then in hypothetical counterexample every descendant profile on D must vanish by small-surplus no-profile theorem (S<=25 includes this). By §1 old profile must be scalar indicator N_H[h], d_H(h)=10. Other three highs remain adjacent h, so N_H(h) consists of them and SEVEN original low vertices U.

In H−h other highs K3. Every z∈U must adjacent to ALL THREE other highs: if z missed one high h_j, seed it together with h_j in that reserved independent class then extend all three maximal sets and BK9 (ordinary residual max degree<=9). This yields two neighbors of h sharing a label in H−h, contradict rainbow. Thus U vertices adjacent all FOUR original highs of G (since neighbor h already). Each degree11 such root contributes at least3 to repeat incidence x, each degree12 contributes4 to m. Hence S>=3*7=21, contradiction if S<=20.

Therefore for four-high K4 and S<=20 it SUFFICES to find any arbitrary-length partial-payment free closure with nonzero actual exterior affine profile **just BEFORE** a greedy first-high deletion. There is no concern about cancellation at that high: every way would imply 7 four-high common low neighbors that exceed the available incidence budget. Covers high current degree10 and all slack cases. It does NOT guarantee a retained nonzero profile before absorption; could disappear at earlier ordinary step or via degree-list batch.

## 3. Batch annihilation interpreted as weighted neighbor-color balance

For arbitrary AT batch B with moment transfer r_i=T_i(w|_B), suppose old invariant on H nonzero and new profile on J=H−B identically zero. Then

    w_z = sum_{i∈B,z~i} r_i  (z∉B),    s=sum_B r_i.

So on EVERY proper 11-coloring of H, for each color c,

    sum_{u∈B} w_u [color(u)=c] +
      sum_{i∈B} r_i * #{z∉B:z~i, color(z)=c} = sum_B r_i.

This is an exact structural condition on smaller H; arbitrary order. For even degree-list cycle B and uniform nonzero aggregate a, transfer r_i=a/2; dividing by a/2 gives

    sum_{i∈B} #{z∈N_H(i): color(z)=c} = |B|     for every color c

because each internal cycle vertex has degree2. It forces a global palette-balanced cycle at current degree11, weaker than each vertex individually rainbow, but useful for comparing Kempe/recoloring moves. No nonvanishing theorem yet for batch annihilation.

Next use this characterization together with root-source selection, multiple profiles and exact color classes to avoid the first annihilation, or prove no such frozen regions can occur in actual induced exteriors. Universal bound remains12.
