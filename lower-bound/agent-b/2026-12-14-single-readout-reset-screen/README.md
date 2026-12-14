# A resettable vertex must be seen by a universal readout

Let H be nine-chromatic. If H-v has a proper eight-colouring, any one-new-vertex extension in which the new vertex misses v is nine-colourable: use a fresh ninth colour for both. This works without any assumption on the other new contacts or their page ownership.

For each of the two [41-vertex old-tip fork controls](../2026-12-14-old-tip-fork/README.md), every one of the 37 non-guard old sites resets in this sense. The portable verifier checks 74 explicit eight-colourings of the two vertex-deleted graphs. A ten-colour one-new-vertex extension would need at least 37 new edges. There is room for at most 21: two planar pages on 42 vertices have at most 240 edges together, and the intact fork already has 219. This excludes every **one-new-vertex extension of either intact labelled fork**, not edge replacements, other old graphs, or joint receivers.

There is a second application when two adjacent guards have designated colours. A support that misses a non-guard resettable vertex cannot hit all seven non-guard hues in every proper old nine-colouring: pin the guards in the old eight-word, then assign the fresh non-guard hue to the missed site. Thus a single guaranteed guard-colour copy is impossible here even before choosing how to use its colour. A constructive alternative is to overlap several nine-critical subgraphs and arrange their sites outside the support so that no independent set can meet all of those subgraphs. An absent hue would otherwise have to supply exactly such a set. Another alternative is to use comparisons that eliminate different old words jointly, as the fork already does.

Run `python -S replay.py`. No solver is needed.
