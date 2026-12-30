# Exact-penalty palette optimization: singleton caps, colorable big side, overload exclusion

30 Dec 2026. Alternative arbitrary-order attempt to bridge the simultaneous-move gap. H4 specialization uses high-free S7 and four singleton palettes for fixed high labels. General local bounds work with ANY fixed high11 coloring, >=2 singleton sinks. Define q_i(P) as minimum number of original low vertices to DELETE to properly list-color part i with all highs fixed. Let q=sum q_i. Optimize

    W = Phi + q,

then minimize q, then minimize number of deletions in nonsingleton palettes (q_S for H4). (Further tie-break not yet determined.) Unlike minimizing Phi alone, permits a few overloaded lows but allows paying a one-unit potential rise with an actual reduction in uncolored vertices, if possible. No false assumption q=number of bad components when degree caps fail.

## 1. Exact move bounds

Moving one low from i to j can decrease q_i by at most1 and increase q_j by at most1; total q changes between −1 and +1. If a low v has own excess >=1 (same-part degree exceeding palette size), some other part has excess <=0 since total excess=d_G(v)−11<=1. If own excess >=2 or destination excess<0, move decreases Phi by >=2 and increases q by <=1, contradict W min. Therefore ANY overload has original d12, own excess1, ALL other excesses0. For every other palette move its Phi change is −1. Minimal W then forces change q=+1. In particular removing v from its own part must NOT reduce q_i, and adding it to ANY other part must increase q_j by1. Equivalently no overload lies in any minimum deletion set of its own part: a vertex is in such a set iff its deletion reduces q_i by1.

For any part with q_i>0, pick a vertex v in some minimum deletion set. It is not overloaded. It cannot have own excess<0: after removal other q_i−1 deletions and coloring, v would see at most r_i−1 same-part neighbors and could be colored greedily, contradiction. Thus it is saturated, and has >=k−2 zero-cost destinations.

## 2. Concentration of deletion cost in singleton palettes

Designate at least two singleton palettes as sinks. If q_i>0 outside them, choose v in minimum deletion set of part i as above and a zero-cost destination among sinks (at most one forbidden). Removing v reduces q_i by1, adding to sink increases q_j by <=1. W cannot decrease; hence q unchanged, and tie objective nonsink deletion cost strictly decreases, contradiction. Therefore all nonsingleton sides are ACTUALLY colorable, even though some low vertices may have one degree overload there. In H4, S is a proper7colorable low graph, not necessarily maxdegree7 (max8).

## 3. Singleton palettes in fact have no overload

In a singleton palette any low has total same-part degree<=2 by §1. Deletion cost is vertex-cover size of monochromatic edges with deletions restricted to lows; any low adjacent to same-label high is forced into every deletion set (highs fixed). Such low cannot be overloaded by §1.

If any overloaded low exists in a singleton, it has two low same-part neighbors and no same-part highs. Thus there is a low path or cycle component containing a degree2 low. If it also has forced endpoint deletion from same-label highs, remove those forced vertices first; an inner low degree2 adjacent to a forced vertex may now be isolated, so need check boundary. For a path with an endpoint low having one high neighbor, that endpoint already total degree2 and forced deletion, IMPOSSIBLE by §1. Thus any component containing a degree2 low cannot have any same-label-high contact (endpoints touching a high would be overloaded forced; internal high contact would exceed2; singleton separate). The component is just an ordinary path/cycle with at least3 vertices. There exists a minimum vertex cover containing a degree2 vertex: path choose its second vertex in a minimum cover (pair edges or alternate choices), cycle use any vertex by symmetry. This is an overload in a minimum deletion set, contradiction. Therefore singleton palettes have actual low total degree<=1, defects exactly blocked singletons or isolated low-low edges.

## 4. Crucial overload exclusion at every singleton defect

Let u overload in a nonsingleton part. It has exactly one neighbor in EACH singleton palette, because all other excesses0. Moving it to a singleton decreases Phi by1, hence by §1 MUST increase that singleton's q by1. If its unique same-label neighbor v is a low already in a bad singleton component (either blocked by a high or in isolated low-low edge), then there is a minimum deletion set of that singleton containing v. Deleting v already covers new edge uv, so adding u does NOT increase q, contradiction. Thus **no overloaded nonsingleton low is adjacent to any low singleton defect endpoint**.

In H4, any bad singleton v therefore has only S-neighbors with d_S<=7. Its own palette degree1. All other palette excesses>=0, with at most one +1, so d_S(v)=7 or8. Moving v to S at zero cost if d_S=7, or cost1 if d_S=8, deletes one singleton defect. If S+v is 7colorable, the zero move strictly decreases W (case7) or the +1 move preserves W but decreases q (case8). Hence every singleton defect v is blocked by non-7colorability of S+v. The latter has maxdegree<=8, because v has no overloaded S-neighbor, and S already maxdegree8.

This creates a new specific bottleneck: S proper7colorable but may contain degree8 vertices, all anticomplete to actual singleton defects. In each extension S+v, any 8critical witness contains v; its degree8 vertices consist of current S overloads plus v if degree8 and its saturated S neighbors. If no existing S overload, previous analytical single insertion proof would apply only after recovering its saturated-neighbor clique argument (requires Phi global min, not W min). We must not silently reuse that argument here.

## 5. Possible exchange through overload in F

If a degree8 overload u in S is such that S+v−u 7colorable (not guaranteed by choosing one F critical witness; other witnesses may exist), move v into S and u into v's old singleton. They are nonadjacent by §4. If d_S(v)=8, potential costs +1 and −1 sum0. The singleton loses v's defect and adding u creates at most1 new defect (its old unique singleton neighbor unaffected), S proper. Thus W and q do not increase, and if singleton q increases1 and total q same we have a new optimum with the defect transferred from v to u, preserving q_S=0. If d_S(v)=7, total potential decreases1, immediately impossible under same joint colorability assumption. Need find a termination measure or prove overlap of all 8critical witnesses forces such u. Current degree-square / overload count effects from swap not clearly monotone.

No full proof. This exact penalty differs from prior pure Lovasz min: q is actual minimal deletion count, and objective comparisons are explicit; degree8 overloads not arbitrarily assumed absent. The no-adjacency lemma provides useful separation between defects and overloads at arbitrary order.
