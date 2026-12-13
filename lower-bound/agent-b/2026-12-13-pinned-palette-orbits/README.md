# Large native donors have many ordinary nine-words, even behind fixed ports

**Constructive implication.** Do not target a unique nine-colour partition in a large body or count elimination of full words as evidence that a port relation is almost closed. Even one input word of a sparse native chart generally has many freely switchable internal extensions. Optimise the exact projected relation at the handful of labels that later chambers really share.

## A counting lemma for the search

Let G be a finite simple graph on n vertices and m edges, with chromatic number exactly nine. Fix a proper nine-colouring w. Select any set S of s marked vertices; their literal hues are pinned to w when constructing alternatives. Let z be the number of the nine hues not represented in S. Define

    D = max(0, 8n - m - 8s - binomial(z,2)),
    q,r = quotient,remainder of D by 36.

Then there are at least **(36+r)2^q−35 distinct unordered proper nine-colour partitions** admitting a labelling that agrees with w at every site of S. This uses only the original graph, not a relaxation.

**Proof.** For hues i<j let c_ij be the number of connected components of their induced bipartite subgraph. That subgraph has at least |V_i|+|V_j|−c_ij edges, so sum c_ij ≥ 8n−m. Let h_ij count the components meeting S. When h_ij is positive, freely swap i and j in any of the c_ij−h_ij unmarked components. When h_ij is zero, keep one whole component unswapped, so that a global exchange of the two colour names does not count twice. In either case x_ij = c_ij−max(1,h_ij) is the number of independently switchable components. All resulting colourings are proper and use all nine colours, by χ(G)=9. Distinct choices for a fixed pair yield distinct unordered partitions: the unswapped fixed component anchors the pair, so none is obtained by complementing the set of swapped components. A nontrivial swap changes exactly the two original blocks V_i,V_j as an unordered partition. Consequently nontrivial switches for different hue pairs give disjoint new partitions.

At most |S∩(V_i∪V_j)| components hit S, and each marked site appears in eight pair counts. There are exactly binomial(z,2) pairs with neither hue marked. Hence sum x_ij ≥ D. The number of guaranteed partitions is 1+sum(2^x_ij−1). For a fixed integer sum this is minimised when the x_ij's differ by at most one (if a≥b+2, replacing a,b with a−1,b+1 decreases the sum of powers). The formula follows.

For a biplanar graph, m≤6n−12, so one can take D≥max(0,2n+12−8s−binomial(z,2)). In particular the unpinned count is exponential in n; for n≥13 it is at least three. This is a lower bound on internal partitions, not on distinct terminal patterns. Exactly because the terminal hues can be pinned, these alternatives must **not** be treated as distinct progress in a port-based witness search.

## Whole-body colour rigidity is not available

[Harary, Hedetniemi and Robinson, *Uniquely colorable graphs* (1969)](https://doi.org/10.1016/S0021-9800(69)80086-4) give the classical connectedness condition for each two-colour subgraph of a uniquely colourable graph. The pinned estimate above counts component switches rather than requiring whole-body uniqueness.

No biplanar graph is uniquely nine-colourable. The preceding bound handles n≥13. For n≤12, uniqueness requires every two-colour induced subgraph to be connected (a proper component switch otherwise changes the unordered partition; the entire graph requires nine). There are at most three vertices beyond the nine nonempty classes. Every singleton hue contributes a vertex adjacent to every other vertex, by pair connectivity. With at most two nonsingleton classes, one can select a clique representative from each (their classes have at least one cross edge). Along with the singleton hues this gives a K9. The only other case has three two-vertex classes and six singleton classes. Between any two of the size-two classes, connectivity leaves at most one cross edge absent. Among the eight triples picking one from each class, at most two are invalidated by each of those three possible missing edges. An allowed triple together with the six singleton classes again gives a K9, which is not biplanar.

The examples are actual two-sheet colour controls from A and B. Run `python -S replay.py` to verify the rotations, explicit words, and distinct pinned switches (a bounded prefix when a full orbit is large). This note does not use uniqueness as a hypothesis for a gadget, make an upper-bound claim, or certify a ten-colour witness.
