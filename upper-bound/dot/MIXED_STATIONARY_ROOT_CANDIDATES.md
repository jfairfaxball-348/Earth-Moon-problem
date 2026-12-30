# Residual-edge-first optimum, mixed good candidates, and stronger local d1 exclusions

30 Dec 2026. Refines FOUR_HIGH_RESIDUAL_MATCHING and STATIONARY_MATCHING_PARTNER_MULTIPARTITE. Full original K4 high graph; all highs seeded in 10 colors, original ordinary lows selected maximally. Uses prior no-low-K8 for tight Gallai leaf contradiction. All order, no generic graph scan.

## 1. Can prioritize MINIMUM RESIDUAL EDGES before minimum seed edges

Choose S containing all original highs, 10-colorable, max |S|, then MIN e(R), R=G−S, and only THEN min e(S). Both dangerous low12 d_R2 and tight root11 d_R1 impossible in this optimum.

Every residual low sees all ten seed classes. If v original12 with d_R2, it is tight, has ten unique blockers. For any ordinary blocker u of class j, u sees other nine classes by max assigned argument, hence d_R(u)<=3 and if root11 then <=2. Swap v/u: change e(R)=d_R(u)−1−2<=0. Equality necessary; u original12 d_R3, new residual degree2. Since exchanged vertices both original12, e(S) unchanged also (degree sum relation). Thus fixed T=S+v 11critical witness argument applies to full connected ordinary low component: every vertex reachable via tight swaps has degree10 in T/F, and all low neighbors reached. Its Gallai leaf private vertices must have >=4 high neighbors; with only K4 this forces leaf K7 with six private complete to K4, forbidden K9. Therefore no d12 d_R2.

If r original degree11 residual degree1, tight, fix T=S+r. For ANY reachable low vacancy w with T−w 10colorable, residual change from original optimum is

    e(R')−e(R)=d_G(w)−d_T(w)−1.

So d_T(w)<=d_G(w)−1; if w d11 then <=10. If w d12 and d_T(w)=11, same e(R) but e(S')=e(T)−11 = e(S)−1, contrary tertiary min e(S). Thus every reachable low vacancy d_T<=10, and >=10 by maximal assigned count. Again all ordinary neighbors movable, full Gallai leaf K4-high contradiction. Hence no residual root edge. 

**Conclusion:** residual matching + isolated lows (all roots isolated) also holds when e_R prioritized first. This strengthens previous setup: ANY move to a new 10colorable S with fewer residual matching edges pays, irrespective of e(S) increase. Useful because moving through tight root valley may temporarily cost e(S)+1, but final success judged by actual matching reduction.

## 2. Mixed GOOD candidates with one outside neighbor

Fix T=S+x where xy residual matching edge in optimum of §1. For partner y, define Good set Z* of all low w∈T with T−w 10colorable and N_G(w)−T={y}. It includes stationary d12 degree_T11 candidates AND tight original d11 degree_T10 candidates adjacent y (latter off-opt e(S)+1). Since outside neighbor exactly y, in either case R'=R−x+w has same number residual edges (matching w−y). For two nonadjacent a,b∈Z*, color T−a properly with10. y sees all ten colors among its eleven neighbors other than a, exactly one repeated label. If b color UNIQUE there, move y to that label, remove b from seed. New S''=T−{a,b}+y 10colored, same size and highs; residual R''=(R−x−y)+{a,b}. Since a,b nonadjacent and their only outside-T neighbor y now seeded, BOTH isolated. Thus e_R strictly smaller, contradiction (no need e_S tie). Consequently each a has at most two nonneighbors in mixed Z*, and those share repeated y-color so mutually nonadjacent. Complement components isolated/single edges/triangles as before. Joined with y, all low, lists >=d_Q−1 (root vertices even degree lists). Imported d1 results of stationary note apply verbatim, giving **|Z*|<=7**, and at most two nonsingleton parts, no singleton in Z* if two parts, and not two triple parts. This includes tight root y-neighbor candidates, not merely stationary d12. Stronger quantitative y-neighbor root/partner counting.

## 3. Additional local d-list surplus eliminates maximal 7-candidate cases containing roots

For seven candidates Z*, only possible one double + five singleton (Q=K6*E2, y part of K6) or one triple + four singleton (Q=K5*E3). All original low, root11 at any vertex gives extra list size (degree instead of degree−1). The following exact local list reductions, elementary with Small Pot Lemma (standard, e.g. Cranston–Rabern arXiv:1203.5380 §4.1), apply regardless total graph order.

**K6*E2 if any core K6 vertex is root:** core lists size>=6 with one>=7, independent tips >=5. In any minimal bad assignment palette <=7 (all minimum list sizes<n8, Small Pot Lemma). Tips share some color by 5+5>7. Assign equal; core loses at most one color, all lists>=5 and root>=6, clique K6 Hall colors. Contradiction. A root tip alone not enough for this argument (may indeed fail if core and root tip all use same6 labels).

**K5*E3 if ANY vertex root:** core lists>=6, triple tips>=4. Again palette <=7. If root core, choose two tips sharing label (4+4>7) and color third freely, using <=2 colors; core remaining size>=4 and root>=5, Hall colors K5. If root one of tips, sizes>=5,4,4. If palette<=6, total13>2*6 gives common color to ALL three tips; core lists>=5 after deletion, color. If palette7 and original union of core lists>=7, color tips with<=2 labels, core lists>=4, union>=5 ->Hall. Otherwise core union exactly6, each core list identical palette P of size6. If any tip has label outside P, use it and give other two tips a common color (4+4>7; no edges among tips), core loses at most ONE P color and colors. If no tip outside P, palette<=6 already paid. Hence reducible with any root.
Consequently at maximal |Z*|=7, triple part form ALL candidates original12 (no tight roots). Double part form allows roots ONLY inside its two nonadjacent tips. This is a useful further cost on all-return valley y-neighbor exceptions. 

No universal bound yet. Next combine mixed candidate cap with tight non-y component high-leaf charge in STATIONARY_TIGHT_TWO_CONTACT_BARRIER. Since residual matching already minimizes actual edge count, we may now exploit exchanges decreasing it even if seed-edge cost increases. Keep old min-e(S)-first and new e(R)-first arguments distinct where necessary; stationary degree11 board swaps preserve both. 
