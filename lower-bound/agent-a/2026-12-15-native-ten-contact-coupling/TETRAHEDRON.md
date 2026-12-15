# Four coupled receivers on the same donor

Grow the 44/227 triangle to a **45/236** control. Add site 44, its three comparison edges to the previous receivers, and old contacts **11, 21, 22, 28, 31, 35**. Move the single old edge 31–35 from page 0 to page 1. The verified pages have **115+121** edges and the Euler slack is **22**. All six edges of the new receiver K4 are on page 0. There is no K8, so there is no terminal K9-minus-edge support in this control. There is only one exterior component.

In the saved new donor colouring all four lists are the same three hues. The previous triangle has six extensions. The K4 has none; removing any one of its six comparisons restores exactly six extensions. Thus the positive ladder reaches a fourth, genuinely later cut without sacrificing the earlier ones as graph constraints. A separate proper nine-word still survives. The controls do not raise the lower bound and are not in the solver frontier.

The reusable rule is Hall's matching condition: when the receiver graph is a literal clique on r sites, a fixed old word extends exactly when every subfamily of receiver lists has a union of size at least the subfamily size. The case of r identical lists of r−1 hues blocks the word while requiring every comparison. A missing edge of the receiver clique restores (r−1)! extensions in this case: the ends of that missing edge must be the only pair sharing a hue. The useful construction constraint is to distribute the old contacts across genuinely different regions while keeping comparison edges drawable, not to build many disjoint copies of a dense module.

Run `python replay-tetrahedron.py` after the triangle and pair replays.
