# Exact harmonic plateau at load six: root barrier and almost-total minimum-defect mobility

30 Dec 2026. New all-order arbitrary-high mechanism using the exact Euler load 6 instead of strict 6−epsilon. Extends CANONICAL_WEIGHT_SOURCES and WEIGHTED_DEFECT_DEGREE11. No BK assumption for these reductions; no graph-order bound. Work only in hypothetical connected edge-maximal minimum biplanar non-11-colorable G with at least one original high (the no-high case is closed under owner BK assumption).

## 1. Exact canonical plateau

For z>=0 minimize

    Phi(z)=sum_(uv in E) log(exp(z_u)+exp(z_v)) − sum_v (d(v)−6) z_v.

Same coercivity proof as CANONICAL_WEIGHT_SOURCES, now lambda=6: logsumexp >= max z, lower homogeneous function is integral [6|U_t|−e(U_t)], positive for ALL nonempty U by hereditary biplanar edge bound (small sets immediate), so minimum exists on nonnegative orthant. c_v=exp(z_v)≥1. L(v)=sum_(u~v)c_u/(c_u+c_v). KKT gives L(v)=6 if z_v>0 and <=6 if z_v=0. Some z=0 since sum L=e<6n. Define plateau M={v:c_v=1}.

Every v∈M has d(v)<=12 (every neighbor contributes ≥1/2). If d(v)=12 then equality at load6 forces EVERY neighbor to have c=1. Thus **ALL original degree12 plateau vertices have their ENTIRE original neighborhoods inside M.** Plateau has no high vertices, and only original degree11 roots may touch outside. This is stronger than strict lambda<6 where every minimum vertex is a root: exact plateau may contain large closed degree12 interiors, separated from arbitrary high graph by degree11 roots (whose induced graph is already Gallai).

Put sigma_v=12−2L(v)>=0, supported on M; zero at degree12 plateau positions. For min root x,
    sigma_x=1−sum_(y~x)(c_y−1)/(c_y+1).
Total sigma=12n−2e=24+2b (b shared edges in completed layers). M proper because high exists, G connected. Let l_M number plateau roots. Cut current
    sum_(xy in cut(M),x∈M) (c_y−1)/(c_y+1) = l_M−(24+2b)>0.
Hence l_M>=25+2b. All cut edges incident to min degree11 roots; each root total outward current <=1. The root-only separator is an actual arbitrary-order consequence of exact harmonic equilibrium, not assume min plateau small or connected. Every component of M containing a d12 vertex has some root (otherwise all vertices closed in M and degree12, component isolated in G).

## 2. Globally minimum defective edge on plateau, if M has an edge

Harmonic edge weight w_uv=c_uc_v/(c_u+c_v)>=1/2, equality iff BOTH endpoints in M. If M has any edge, some nontrivial connected component of M has a degree11 root, hence an edge incident to a root. Every root edge is realizable as sole monochromatic edge in 11-labeling by coloring G−root properly; all 11 neighbor colors appear once or G colors. Thus global minimum total defect weight EXACTLY 1/2. Every one of its minimizers has a SINGLE bad edge inside M. We can also start such a defect at ANY min root with min neighbor, along ANY min incident edge.

Degree12 plateau endpoints have all their neighbors on plateau. In every one-defect coloring, each endpoint sees all 11 colors (otherwise recolor properly), and its own color appears exactly once (the other bad-edge endpoint). A degree12 endpoint therefore has exactly ONE doubled COLOR, occurring at two distinct other neighbors, and all other neighbor colors singleton. Recoloring endpoint to any singly occurring neighbor-color places the unique defect on that edge, with same globally minimum weight if neighbor in M. At a degree11 endpoint all colors singleton, so any incident plateau edge can be chosen. This is an actual defect mobility statement independent of high degrees and no requirement that weight perturbations preserve the same minimum edge.

## 3. Unvisited interior is INDEPENDENT by triangulation propagation

Let M' be union of nontrivial connected components of G[M] (omit isolated min roots). Let U be vertices of M' that occur as endpoint in SOME sole-defect globally minimum coloring, and W=M'−U. All nonisolated min roots belong to U, and all their M neighbors also, by root realization on each edge. Hence W consists entirely of original degree12 vertices, all original neighbors inside M' and no root neighbors.

For any v∈U with a W neighbor, v cannot be degree11 (otherwise incident plateau edge itself sole-defect realizable). Choose any globally minimum defect with endpoint v. Every W neighbor must use the doubled color at v: if its color singleton, recolor v and W vertex becomes endpoint, contradiction. Thus v has <=2 W neighbors; if two, they are SAME color in this proper-except-one coloring and NONADJACENT. In particular there exists NO triangle with one vertex U and two W.

Now suppose any edge ab inside W. It belongs to some completed triangulation T. In each face on this edge third vertex adjacent to W, hence on M' (degree12 W vertices have all original neighbors in same plateau component). Third cannot U since triangle U-W-W impossible; thus both faces all W. Across any edge of any all-W face, its adjacent face likewise all W. Connectedness of spherical dual propagates to EVERY T face, forcing all vertices in W, contradiction to nonempty U or high outside M. Therefore **W independent** (in either layer and union). Consequently each w has 12 U neighbors, each v∈U at most2 W neighbors:

    12|W| <= 2|U|, i.e. |U| >= (6/7)|M'|.

This is a true all-order near-total reachability: at least 6/7 of entire nontrivial low plateau vertices can participate in globally minimum sole defect, and every remaining one is independent original-d12 with no high/root neighbors. In each connected component of M' same local argument gives count once W known independent globally. No finite configuration search. If M independent (all roots), this particular minimum 1/2 mechanism unavailable; use strict weights prior method.

## 4. Two useful follow-up constraints and scope

At every v∈U adjacent W, chosen minimum-defect assignment has v's W neighbors all on doubled color. If a W neighbor a had available alternate color unused on its own neighbors, we can recolor a to it without adding defect. If v had two W neighbors on repeated color q, recoloring a makes q singleton at v (other duplicate member) and since plateau edge equal cost, move defect to that W neighbor, contradict W definition. If v had one W neighbor, recolor the OTHER q-neighbor if it has a free alternative, similarly would allow defect to W. For two W neighbors in particular both must be frozen (all ten other colors seen); alternate-color argument only claimed in actual assignment where v endpoint. No claim of uniform fixed color across all colorings of W.

Plateau root boundary in each completed page separates any interior degree12 plateau region from higher-weight vertices. Planar minimal vertex separators lie in closed link/face boundary walks, and degree11 root induced graph Gallai; potential route is to use their clique/odd-cycle geometry and new FULL_GALLAI_ANNIHILATION_BARRIER/free-closure rules. Need actually prove a useful separator or plateau-spanning free history, not assume it. Also useful: if any min root edge has d12 mate, mate has NO high contacts anywhere, unlike strict-weight prior low-low pair. Thus high obstacles close to one hub disappear; root itself may see highs if at plateau boundary. If root is interior (all min neighbors), both hubs high-free. Seek direct reduction of high-free min edges using arbitrary-length two-fan/quotient proofs. Still no universal bound 11; upper bound remains12.
