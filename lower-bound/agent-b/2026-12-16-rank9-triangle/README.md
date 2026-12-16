# A native three-way colour constraint on a genuinely nine-chromatic donor

The board is the existing literal K8-free 29/134 donor. Its two Hajós joins certify that eight hues do not suffice, independently of any split computation. Use its original 68+66 page assignment. The new construction attaches three real receivers and draws all three receiver comparisons on page 1. Each receiver has seven actual old contacts. No old edge was added, deleted or reassigned. The result is a **32/158** native control, with pages **78+80** and 22 edges of two-page Euler slack. The old proof transfers to this supergraph, and an explicit nine-word gives exact chromatic number nine.

For the literal donor word in the packet, all three lists are `{3,4}`. Every two of the three receiver comparisons can be satisfied, but all three cannot. Thus the obstruction is genuinely ternary; an independent bank or a bank with just one comparison would not reject this word.

Six additional old–receiver spokes preserve both splits and the same K8-free condition. The **32/164** endpoint has pages **83+81** and still admits nine. Ten explicit old nine-words that extended in 32/158 no longer extend in 32/164. For one, the new lists are `{7}, {5,7}, {5,7}`, so its new rejection again needs all three receiver comparisons. This is a lower bound of ten newly excluded literal words, not an exhaustive donor-colouring count, and neither graph is a ten-colour witness.

`python replay-rank9-triangle.py` independently checks the donor certificate, both same-label splits and rotations, the proper nine-words, K8-freeness, and every listed rejection, including the edge-deletion tests for the two minimal triangle obstructions.

## A real bridge between two triangles

Starting from 32/164, attach a second triangle with three seven-contact receivers. Preserve every one of the first graph's 164 page assignments. The resulting **35/188** control has two 94-edge pages. The six exterior sites induce exactly two disjoint triangles and the single bridge **(31,32)**. It still contains the exact nine-critical 29/134 donor and admits nine.

The literal old word `bridge_blocked_word9` has receiver lists `{1}, {8}, {7,8}` on the first triangle, and `{4,7,8}, {4,8}, {4,8}` on the second, before imposing the bridge. Both triangles separately extend the word. The first forces vertex 31 to hue 7, and the second forces vertex 32 to hue 7. The actual bridge alone rules out their combination. A different saved 32-site word leaves each new terminal with `{0,3}`, so the second triangle also gives a new separate three-way cut on the full strengthened first graph. The replay certifies both statements as well as the two labelled pages and an ordinary nine-word.
