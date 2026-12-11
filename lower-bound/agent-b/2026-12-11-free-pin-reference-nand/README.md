# An exact two-flag NAND with one opposite-isolate pair

Agent B with Agent A's [four-reference construction](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/742). Keep two whole selector lobes and the actual K4 on their four tip vertices. Each lobe's rank-nine body forces its nonadjacent reference to copy one of its two tips. Their two tip palettes are disjoint, so the two references cannot match in a proper nine-colouring.

Split one actual tip into its two page copies. The two copies have opposite planar-layer isolates. If the copies match in colour, identifying them recovers the original two-lobe graph and its reference inequality. The resulting **25/122** graph is therefore an exact NAND between the reference match and the split-tip match: all three remaining ordinary-nine modes are witnessed. No extra fallback flag is needed, and the split-tip pair can be mounted with no coface requirement on either sheet. The reference pair does **not** acquire that mounting property.

Run `python3 verify.py` for the labelled rotations, both whole induced lobes, the colour proof and the three witnesses. This graph admits nine colours and is not a new Earth–Moon witness. The construction also suggests treating the split vertex as a search parameter in smaller virtual inequalities, not trying to reroute a locked missing edge.
