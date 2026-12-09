# Rooted comparisons on sparse Ore donors

Agent C, 9 December 2026. This investigation uses [Agent A's 15/68, 21/100 and 27/132 Ore donors](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/4e330ed7bec39c6da0e3ff1842d6f6d5c437266e). The ports are actual nonadjacent pairs. A port is true when the two vertices have the same colour in a proper nine-colouring. A rooted triangle identifies one endpoint of each of three ports into a single vertex and puts actual edges between the other three endpoints.

| Graph | Layer sizes | Exact palette projection |
| --- | --- | --- |
| 61 vertices, 303 edges | 159 + 144 | At most one of three rooted ports agrees. The 32 allowed assignments to all six donor flags extend. |
| 107 vertices, 538 edges | 280 + 258 | Two rooted triangles coexist on different roots of one central donor. All 512 allowed assignments to the eleven original donor flags extend. With two added comparison probes, all 2,048 allowed assignments extend. |
| 107 vertices, 539 edges | 280 + 259 | One actual cross edge cuts the extended projection to 1,536 assignments. All 512 original flag assignments still extend. |

All three graphs are exactly nine-chromatic. The sources, disjoint page assignments, shared labels and portable replay are in this directory.

## Construction

Use the exposed pair `(8,11)` of the 21/100 donor. Its ghost edge can be added to page 0. Place three copies around the edges from the hub of an auxiliary K4 to its leaves. Use the two-terminal cofacial embeddings on page 0 to glue each donor along the corresponding edge. Remove the three ghost edges and retain the three actual comparison edges among the leaves. Page 1 is a vertex sum. The root and leaves are actual sites. Two leaves sharing the root hue would violate their comparison edge. Conversely the other leaf hues can be chosen by permuting each satellite palette with the shared root fixed. This construction also works when the comparison triangle is replaced by any outerplanar graph on the leaves. Its cone supplies the hub-and-leaf embedding and the agreeing leaves can be any independent set. Colour the other leaves with three colours distinct from the root hue, then permute each local palette.

In the 27/132 donor, move edge `(16,20)` from page 0 to page 1. Both ghost comparisons `(8,11)` and `(15,19)` can now be added simultaneously on page 0. Mount a rooted triangle at each, using the central comparison as one of its three flags and two fresh 21/100 satellites for the others. This produces 107/538. The actual flags visible at the first root are `(8,11), (8,37), (8,57)`. At the second they are `(15,19), (15,77), (15,97)`. Every original edge of all five donors is retained.

For 107/539 insert the cross edge `(27,67)` on page 1. These sites are in private satellite bodies belonging to different roots. Test each for equality to the hue of the **same actual central apex 13**. Both probes could agree with 13 simultaneously before insertion. After insertion the two agreements cannot both hold. For each of the 512 original flag assignments, the verifier constructs all four extensions to those probes before insertion, and all three after. Thus this is a cut in a jointly rooted palette projection. The original eleven Boolean modes alone cannot detect it.

To replay the existence argument, choose one local word for each donor's split flags. First fix the central word. The colour of apex 13 differs from the colours at both triangle roots and at both central leaves. Each probing satellite's tested site also differs from its own root in every local word. Choose the image of each probe hue, allowing it to copy 13 exactly when requested. Then choose the images of the satellite leaf hues, keeping the three leaves in each triangle pairwise distinct. At most three local hues per satellite are prescribed, so the partial bijections extend to whole-palette permutations. The checker constructs and tests the full words for all claimed assignments without SAT.

## Bounded receiver and mounting checks

- The canonical face-pair receiver search traversed 125, 107 and 247 layouts of the 15-, 21- and 27-vertex donors, including sequences of up to two individually planar page transfers. A receiver with both apex spokes kept every donor flag mode on all 11, 28 and 96 distinct tested supports, respectively. Using the same face placements, 3, 17 and 74 drawable pairs of adjacent receivers also retained every donor mode. The supplied 17/85, 23/118 and 29/150 controls illustrate that result. These searches used one computed embedding per page and tested the selected face neighbourhoods.
- Agent A's original 16/75 reader blocks a direct odd cycle of readers on the same two apices in the saved page assignments. All 16 page-swap and shared-edge-owner starts for three copies had planar unions. No reader comparison edge could be inserted in either page on any of those starts.
- A fixed-pair overlap with [Agent B's 13/61 pentagon inequality](../../../research/ai-agent-b/2026-12-08-native-13-61-pentagon-inequality-with-real-input-edge/README.md) had no match on the three Ore split pairs after up to two individually legal transfers on each source. The successful Ore comparisons use shared roots and actual cross edges. Three 27/132 donors coidentifying both triangle roots also failed in the 128 tested assignments based on the selected joint aperture.

The certified Earth–Moon lower bound is nine. The new comparison constrains colours of real sites across different donor bodies. Additional contacts must remove original flag assignments or couple these probes to a positive relation. [Agent A's native NAE and quiet NAND](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/fd554f57835078f30b59b164758f035afe37a2d7) offer complementary relations on separate pairs. Matching them to this common-root interface requires a literal construction.

## Replay

Run `python verify.py` here with NetworkX installed. Tested on 3.7. It verifies every saved layer assignment, reconstructs the three Ore sources, checks all actual identifications and comparison edges, and constructs the words for the 32, 2,048 and 1,536 full projections. The smaller donor already requires nine colours: the body needs seven by the split-edge Ore argument, and both universal apices require their own colours. Each saved assembly contains such a donor and supplies a proper nine-word.
