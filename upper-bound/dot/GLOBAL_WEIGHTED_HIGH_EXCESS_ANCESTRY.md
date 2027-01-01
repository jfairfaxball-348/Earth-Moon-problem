# Simultaneous high-excess ancestry under weight-maximal independent removals

1 Jan 2027, 16:25 UK. **Universal bound remains 12.** Pivot from trying to force a particular private-core exchange to a direct global high-budget removal invariant. Arbitrary minimum biplanar non11-colourable G and arbitrary high-induced H. The weighted-transfer theorem is unconditional; existence of surviving high after three removals uses the already authorized BK9 dependency. No finite-order search.

## 1. One independent deletion transfers high-excess units with full Hall capacity

For stage j let R_j be the remaining induced graph after j disjoint independent removals (R_0=G), target degree B_j=12-j. Define
    q_j(v)=max(0,d_{R_j}(v)-B_j),
    w_j(v)=max(0,d_{R_j}(v)-(B_j-1)).
Choose I_j a maximum TOTAL w_j-weight independent set in R_j, breaking ties by maximum cardinality so it is maximal even at zero weights. Set R_{j+1}=R_j-I_j. Every surviving v loses t(v)=|N_{R_j}(v) intersect I_j|>=1 neighbours. Hence q_{j+1}(v)<=q_j(v) for all survivors. H_j={q_j>0} is always a subset of original high H.

For ANY independent X subset H_{j+1}, each x in X has d_{R_j}(x)>B_j and
    q_{j+1}(x)=w_j(x)-t(x)>0.
Exchange the entire X against N_{I_j}(X)=Y. Weight optimality gives sum_X w_j(x)<=sum_Y w_j(y), so
    sum_X q_{j+1}(x)
       <= sum_Y w_j(y)-e_{R_j}(X,Y)
       <= sum_Y max(0,w_j(y)-1)
       = sum_Y q_j(y).
The last inequality uses that each y in Y has at least one X contact; zero-weight y can only improve the inequality. The stronger first expression explicitly pays every extra repeated owner contact once. This inequality holds for EVERY subset of the SAME independent X.

Replace each x by q_{j+1}(x) demand copies and each y in I_j∩H_j by q_j(y) capacity copies, each adjacent across an actual original edge xy. Full Hall follows from the subset inequality (any partial set of x copies has no larger demand than the complete copies of the x it meets). Thus there is an integer matching routing EVERY unit of surviving excess at X to a distinct capacity unit of some actually adjacent REMOVED high owner. Not just individual neighbour existence or independently reused high charges. Arbitrarily many vertices and arbitrary degrees covered.

## 2. All stages support one compatible backwards ancestry of any independent high survivor set

Perform s such removals, and fix ANY independent X subset H_s. Route all M=sum_X q_s(x) demand units into distinct capacities in I_{s-1}∩H_{s-1}. The set of owners used there is independent in R_{s-1}, since I_{s-1} independent. Each owner carries no more demand than its q_{s-1}. Apply the same Hall argument at preceding stage to the full capacity demands of this independent owner set; restrict the resulting matching to the actually used units. Repeat backwards. The selected owner sets at different stages are vertex-disjoint, and each unit uses original edges between consecutive stages. At every vertex the number of chains passing it is at most its actual stage excess, in turn at most its ORIGINAL excess q_0(v).

Consequently, for EVERY independent X subset H_s there exist M directed-in-time chains of length s through distinct deletion stages (one start at X and one high owner in each previous stage), with no reuse of an original excess unit at any stage. The construction uses only one actual sequence of weight-maximal independent sets. In particular the original budget Q=sum_H q_0 satisfies
    **(s+1) sum_{x in X} q_s(x) <= Q.**
If original H has q_0=1 everywhere, the chains are genuinely vertex-disjoint simple paths in original H. For general excess, shared vertices are allowed only within their explicit integer capacity. This is not claiming simultaneous routes for different, nonindependent X sets, since the weight-maximal exchange inequality only applies to independent sets.

The original Euler identity L-Q=D>=24 makes this a concrete original resource. For instance every independent set of remaining highs after s stages uses at most (L-D)/(s+1) weighted surplus. One may retain the sharper per-stage sum of repeated contacts from section1 when the same owner handles multiple clients. No assumption on cardinality or colorability of H.

## 3. Conditional critical necessity after each stage

Under ordinary BK9 and no K9 biplanar, a hypothetical counterexample must have chi(H_s)>=4-s for s=0,1,2,3. Otherwise remove 3-s additional maximal independent sets containing the color classes of H_s (reserve later prescribed classes, as in the earlier repository proof); remaining degree <=9 and K9-free hence <=8-colourable by BK, restoring 3 removed independent colors gives 11. In particular H_3 contains at least one vertex of q_3>=1. The unconditional capacity-chain theorem then forces an ORIGINAL path of four distinct-stage high vertices with positive excess, not just an arbitrary collection of four high vertices. More generally any independent high-survivor family needs the shared four-layer capacity above. This recovers the simple lower bound Q>=4 (not a new numerical bound), but strengthens it to actual compatible weighted paths for ANY chosen independent survivor family. Ordinary BK for degree9 as pinned Rabern–Vlessis preprint remains explicitly labelled dependency.

## 4. Exact limitation and direct next target

This gives a new all-order common-resource transfer rather than a catalogue of repairing configurations. It does NOT imply that the remaining high graph can be eliminated after three selections; Q can grow arbitrarily. Nor may we sum the capacity bounds across distinct independent sets as if their ancestor routings were disjoint. Need exploit the original two-planar geometry of the actual high-capacity paths and the required high chromatic survivor cores to obtain a global contradiction, or strengthen choices so that surviving Q must vanish. In particular connect the shared budget to surplus of original L and full minimal-counterexample constraints, rather than claiming an arbitrary graph with the same weights is impossible. Upper bound remains12.
