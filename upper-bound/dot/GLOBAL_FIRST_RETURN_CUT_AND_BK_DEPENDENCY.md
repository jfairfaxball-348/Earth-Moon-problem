# First-return cuts for actual critical cores; pinned BK dependency

1 January 2027, 14:20 UK. **Universal bound remains 12.** Research handoff from background reading of Rabern–Vlessis. No further finite enumeration, no re-audit of Wang's manuscript.

## 1. Dependency status, not a new Earth–Moon theorem

The owner instructed on 23 December to use the Borodin–Kostochka degree-bound result as a working assumption, label dependence, and not recheck Wang's preprint. The exact imported theorem is now also stated as Theorem 1.1 of Brian Rabern and Chris Vlessis, [A partition proof of the Borodin–Kostochka conjecture, arXiv:2612.39535v2](https://arxiv.org/abs/2612.39535v2) (26 Dec 2026), namely for any finite simple graph with maximum degree at most k, k>=9, absence of K_k implies (k-1)-colourability. The authors report a Lean 4 formalization. See [pinned proof/audit source, full commit 1264a9301a30fd9bcdb41c44a7c5c96097e99572](https://github.com/brianrabern/bkdb/blob/1264a9301a30fd9bcdb41c44a7c5c96097e99572/proofs/book/BookAudit.lean). Source and statement inspected: the audit checks the BK9 form and the arbitrary finite vertex type theorem, guards against importing earlier final theorems, and checks only the standard three Lean axioms. **Not independently replayed locally.** Do not state that our project has machine-verified the proof, nor silently remove dependence labels. This strengthens the reference for the already authorized assumption, not the unrestricted 11-colour result. The earlier repo dependency note remains historical.

The exchange method in that paper uses the fact that a return to earlier critical support would force an impossibly small cut. The unrestricted-degree Earth–Moon problem cannot directly import their degree-nine partition theorem. The following general cut argument is elementary and unconditional.

## 2. First-return budget and a per-vertex strengthening

For arbitrary minimum non11-colourable biplanar G and arbitrary H, fix any maximum I and actual induced 11-critical K in R=G-I. Choose nonempty Hall-tight independent X contained in the tight set T of GLOBAL_TIGHT_OWNER_HALL_AND_EXCHANGE, Y=N_I(X), I'=I-Y+X. Let K' be ANY induced 11-critical core in G-I'. Define S=V(K') intersect (V(K)-X); define sigma(v)=d_R(v)-d_K(v), so sigma>=0. If S is nonempty, S proper in K' since K-X is 10-colourable by K criticality; also S proper in K because X nonempty. Let Y'=Y intersect V(K').

Each side of any proper nonempty cut of an 11-critical graph admits a proper 10-colouring. Each cross edge forbids exactly 9! of the 10! relative label permutations. Since every permutation must give >=1 conflict, the cut has >=10 edges. Every K' cross edge from S must go to either Y' or a vertex of R outside K, whose contacts to S are bounded by the original exterior slack. Hence
    10 <= e_K'(S,K'-S) <= e_G(S,Y') + sum_{v in S} sigma(v).

In particular for S subset T (indeed enough that sigma identically zero on S), every actual returning core requires >=10 original contacts with returned owners.

Stronger when S subset T: for each v in S, all original non-I neighbours are in K and d_K(v)=10. Write lost(v)=|N_K(v) minus S| and new(v)=|N_G(v) intersect Y'|. Because K' is induced, the neighbours of v in K' consist exactly of its old neighbours in S (10-lost(v)) and its new Y' neighbours. Minimum degree10 in K' therefore implies
    new(v) >= lost(v)  for EVERY v in S,
    e_G(S,Y') >= e_K(S,K-S) >=10.
This is vertexwise replacement of *actual* old critical contacts, not simply a global normalized capacity. If S is a wholly tight overlap and e_G(S,Y')=10, then both cuts have exactly10 edges and new(v)=lost(v) at every vertex. In particular K'[S] is still degree10-tight in K'; the ORIGINAL boundary vertices of S are exactly the RETURNED boundary vertices and the multiplicities agree.

## 3. Exact ten-cut palettes have fixed orientation, not merely a colouring-wise dichotomy

For any fixed proper 10-colourings of the two shores of an exact ten-edge cut, the ten forbidden permutation events have size 9! and partition the 10! permutations. Two events (i,j),(i',j') are disjoint iff exactly one of i=i', j=j' holds. Thus ten distinct forbidden cells pairwise lie in a common row or a common column; because any two with same row and differing columns force all others into that row, this is a full row or a full column. One shore's crossing labels are all one colour, the other's are ten distinct colours.

**The orientation is actually fixed across ALL shore colourings**. Fix one pair of colourings with A rainbow and B monochromatic. Keeping that B colouring, every possible A colouring must be rainbow because B is not rainbow. Keeping that A colouring, every possible B colouring must be monochromatic. This uses independent choices of proper colourings of the shores; no compatibility assumption. The other initial orientation is symmetric. In particular monochromatic-side boundary vertices are independent in that shore, while rainbow-side crossing endpoints are distinct.

In the wholly tight first-return equality of Section2, the S-side endpoints and multiplicities are the SAME in old and new ten-cuts. Hence both cut orientations agree on S (the property is about the same graph induced on S). Both opposite shores have the same forced relation on their own crossing endpoints: both mono or both rainbow, complementary to S. If |Y'|<=9, the return side cannot have ten distinct crossing endpoints, so S must be rainbow in EVERY colouring and every returning endpoint in Y' has the same colour in every colouring of K'-S. Each v in S has new(v)=lost(v) in {0,1}. This is an exact matching of ten original tight boundary vertices to actual replaced contacts, not ten independent possible repairs.

Special case X={x}, unique private owner y, original d_G(y)=11, S subset T nonempty. Then |N_G(y)-{x}|=10, so all ten are in S, y lies in K' and the exact-equality case holds. K' is connected and S union {y} has no edges to the remainder of K': y's entire remaining degree is used, and S's contacts outside S all lie in {y}. Thus K'=G[S union {y}], with |K'|<=|K|. If sizes equal then S=K-x, all original old neighbours of x within K are exactly all original neighbours of y except x. (If sizes smaller, S is not asserted to contain all old K-x.) This is unconditional. It does not show that any such singleton switch has wholly tight nonempty overlap: disjoint return or inclusion of surplus/slack vertices can evade it.

## 4. Exact next obligation

Force an exchange for which no disjoint replacement core can be non10-colourable AND every possible nonempty overlap has inadequate cut capacity (or an impossible forced exact ten-cut relation). The first-return budget alone does not supply that exchange; both disjoint escape and large contact/slack remain live. Use tighter cut-equality orientation and vertexwise replacement rather than only sum inequalities. No new upper bound, no claim of a full proof.
