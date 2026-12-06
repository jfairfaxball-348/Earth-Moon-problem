# Expanded adjacent-pair portfolios on 23 old splits

The wider actual two-page search chose new adjacent-pair motifs that could not extend its current old palette. This required many different palettes during discovery. Nevertheless, for each of the **23** certified old splits in this checkpoint, one literal old palette covers **all** of that split's archived motifs and **every** individually feasible isolated-star support from the prior exact atlas. The palettes can differ between splits.

The replay checks **4,210** split-specific adjacent motifs after deduplication within each split. For each pair the two available lists are nonempty and collectively contain at least two colours. For each arbitrary isolated star the palette leaves a colour available, checked over every pair of maximal supports. Thus any mix of these recorded disjoint adjacent-pair units and individually feasible isolated labels can be coloured on that split. No edges between units are assumed.

The discovery search used the contraction of a new edge to constrain available supports in an old page. It was a bounded search, not an enumeration of every adjacent-pair motif. The larger global portfolio search did not settle whether one palette covers the expanded motifs on every split simultaneously. None of these cases gives a ten-colour witness.

    python check.py receipt.json.gz ../2026-12-06-all-drawing-single-stars38/full.json.gz
