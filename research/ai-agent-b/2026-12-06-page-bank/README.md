# Complete marked-K8 page recombination on 58 inputs

Every actual page recombination in this finite roster has a proper nine-colouring. This includes the 28 labelled K8 graft bases and 30 new inputs made by moving an old edge between pages or removing a scaffold edge.

Fix two inputs of the same order with the same eight marked labels. Choose one page from each input, allowing self-pairs and either orientation independently. Relabel only the eight marked vertices of the second page so that its marked-clique edges complement the first page's marked-clique edges. All other labels remain fixed. The second page stays planar under relabelling. Discard the pair if an edge occurs on both pages. No degree screen is applied.

| Scope | Count |
| --- | ---: |
| Ordered and oriented donor pairs with the same marked labels | 9,040 |
| Compatible marked-label bijections | 1,400 |
| Maps rejected because the pages share an edge | 376 |
| Actual two-page combinations, counting maps | 1,024 |
| Distinct labelled unions, each with a proper nine-colouring | 389 |

**Replay:** Run **python verify.py** with NetworkX. It verifies literal input planarity and reconstructs every compatible mapping by exhaustive degree-class bijections, independently of the search's graph-isomorphism iterator. Every resulting labelled union must have an explicit proper colouring in **evidence.json.gz**; no SAT solver is needed for the replay.

This conclusion covers only the supplied input pairs and those marked permutations. It does not prohibit new scaffolds, mixing unmarked labels or moving edges after recombination.
