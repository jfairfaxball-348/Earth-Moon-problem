# One actual colouring, monotone-distance vacancy flow, and simultaneous repeat budgets

1 January 2027, 08:38 UK. **Universal upper bound remains 12.** This is an arbitrary-order nonseparator direction, intended to avoid double-counting separately stored vacancy states. It gives a static flow from one actual root colouring. It does not assert all possible vacancy paths are monotone and does not yet force the flow to reach high. No BK needed.

Let G be arbitrary vertex-critical non11-colourable, x original degree11, f ANY proper G-x colouring, and L_i={v:dist_G(x,v)=i}. Every graph edge changes layer by at most one. A monotone vacancy path moves from layer i to i+1 at each step using a singleton label at the current vacancy (hence a valid original 11-colour state). Every such path is induced. For i>=2, its current vertex is nonadjacent to all earlier path positions except immediate predecessor, by the distance layering. Therefore the local coloured-neighbour multiset in its vacancy state is exactly determined by original f and the predecessor label, irrespective of the rest of the path. The same is true before testing any forward step, and no chosen labels or colours of the other path vertices need be stored.

## 1. Exact local rules

Every x-neighbour in layer1 is reached by a singleton transfer from x. Its ten other labels occur in the original coloured f-neighbourhood (otherwise the vacancy would colour), with own label absent. In the new state insert its own label at x. The repeat excess at its vacancy equals d(v)-11.

Now v in layer i>=2 reached by ANY monotone path with predecessor u in layer i-1. The final state changes only one original neighbour label of v: u originally f(u)=a receives f(v) as the vacancy moves to v. Hence the original coloured f neighbourhood of v (x not adjacent) has every one of the ten labels other than f(v), and f(u) occurs at least TWICE (else now missing). Total original repeat excess is exactly d(v)-10. Denote m_c(v)=original neighbour multiplicities. A forward neighbour z in L_{i+1} is singleton in this actual state precisely when
    f(z)=a and m_a(v)=2,
 or f(z)!=a and m_{f(z)}(v)=1.
(Forward z never has f(v) as label.) If so the path extends to z. All its earlier positions are nonadjacent to z except v, again by layers. Thus the next state follows the same rule.

We may compute ALL actually reachable monotone predecessor labels by a deterministic layer-by-layer closure: mark every root edge live; for each reached v, test the forward rules over ALL live incoming predecessor labels, marking a forward edge live iff at least one such label permits it. At layer1 use its explicit vacancy state. This really is exact for monotone paths, by induction in layer index, not a graph of incompatible stored colours. A live outgoing edge may use a different prefix path from another edge; we only claim existence of individual valid paths. Every live edge is embedded in the same original f and label count rules.

## 2. Common-state degree budget and sharp low cases

For reached v in layer>=2, all live incoming predecessors have labels that repeat in its ORIGINAL f neighbourhood. All dead forward edges (not usable from any live predecessor) also have repeated original labels, because a unique label different from all repeated predecessor labels always gives singleton. These two disjoint edge sets consist entirely of original repeat-label neighbours. Thus if in(v)=#live incoming, dead_out(v)=#forward edges not live,
    **in(v)+dead_out(v) <= sum_{c:m_c>=2}m_c <=2(d(v)-10).**
This is one-state accounting over all monotone predecessors, not summing separately chosen vacancy states. For layer1 there is just one root predecessor and dead_out<=2(d(v)-11). Root has all eleven forward edges live.

For low11 reached at layer>=2, original excess1: one doubled label, all live predecessors have that same label, in<=2, and EVERY forward edge live (the duplicated occurrence is paid by the predecessor change). This also holds at layer1. For low12 reached at layer>=2, original excess2. Explicit alternatives:
- two distinct doubled labels a,b: if live predecessors include BOTH labels, EVERY forward edge is live (choosing the predecessor with the appropriate repeated label removes that repeat). If predecessors use only a, all dead forward edges have label b, at most 2, and in<=2.
- one tripled label a: live predecessors all a, dead forward edges all a, and in+dead_out<=3.
In any low12 case dead forward neighbours not reached are an independent set of at most two with the same original label (or empty). Thus in any original page, a triangular face with one reached low vertex in layer i and two vertices in layer i+1 cannot have both of those latter vertices unreached. This assertion is limited to BOTH forward tips, not all faces of a general reached-set boundary.

## 3. A combined charge at any next-layer vertex before reaching a high

Each successful incoming edge to z in a later layer comes from a distinct neighbour v; its label f(v) must be repeated at z in the same original f. Thus if z is low11 all live predecessors are nonadjacent to each other (same single repeated label), and if z is low12 their induced graph is bipartite (at most two original repeated labels). In particular a triangular face with two live predecessors and a low11 later apex is impossible, and a low12 later apex with live predecessors on two different repeated labels has completely live forward boundary. This makes the possible topology of the live wave much more rigid than an arbitrary path selection.

For any reached-set R, edges crossing from its reached vertices to UNREACHED vertices in the next layer are all dead forward; degree11 never pays, degree12 at most2. Additional boundary edges going backwards or staying in the same layer are NOT covered by this bound. The earlier unrestricted compatible-vacancy reachability argument cannot be invoked to ignore them. Nor does this prove a shortest monotone path to any high: a successful vacancy route might require a horizontal step or detour.

## 4. Next actual global obligation

Try to charge triangles and backward/horizontal boundary contacts of this one-colouring monotone wave using original completed page face cuts; or optimize the actual root colouring to enlarge it by Kempe swaps at the first nonreached layer without losing previously live wave capacity. A successful extension of this accounting to arbitrary layer detours could remove the independent-state multiplicity barrier. At present the live/dead budgets are exact across the whole arbitrary graph in one f, but the Euler root surplus L-Q>=24 has not forced a high-reaching wave or a successful repair. No universal contradiction yet.
