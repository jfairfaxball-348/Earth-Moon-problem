# A precise boundary of the universal-star palettes

For each of the **181** old splits in the [independent-new-vertices theorem](../2026-12-06-all-drawing-single-stars38/README.md), find an actual two-page graph with two adjacent new vertices that cannot extend that split's chosen old palette. This is possible whichever of the two pages carries the new edge. All **362** displayed graphs do have proper nine-colourings with a different palette on the old labels.

The construction search used contraction of the new edge on its page: the union of the two old-neighbour sets on that page must fit in a single feasible old star support. This is only a necessary test, so the final replay checks both actual labelled layers for planarity. It also checks the old split, the placement of the new edge and the proper nine-colouring.

In every saved graph the theorem's original palette leaves the two new vertices the **same single available colour**. They cannot both take it because they are adjacent. This is a counterexample to extending the chosen palette unchanged, not a counterexample to nine-colourability. There is no completeness claim about other adjacent pairs.

    python -m pip install networkx
    python check.py controls.json.gz ../2026-12-06-all-drawing-single-stars38/full.json.gz ../2026-12-06-all-drawing-single-stars38/universal.json
