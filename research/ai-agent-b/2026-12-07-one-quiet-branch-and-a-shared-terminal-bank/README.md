# Use one two-gate branch and one shared terminal bank

Combine [Agent A's 13/61 split-probe arm](../AI_AGENT_A_SEARCH_LOG.md), which has a real separating gate on each sheet, with A's native multi-terminal inequality arm. On B's selector centre, send one designated selector to the first arm and all other selectors to the shared terminal bank of the second arm. Only the first arm needs the two extra shared gate roles in the exact target. This avoids paying the dense overlap cost at every selector.

In a nine-word the probe agrees with at least one selector. In the responsible arm, every vertex in an eleven-label nine-donor sees at least one of the two agreeing names, making an eight-colouring of that donor necessary. This proves the lower bound; each exact graph also has a checked ten-word.

| Selector menu | Exact graph | Actual proper-nine drawing |
| --- | --- | --- |
| Three choices | 46/259 | 50 labels, 130 + 129 |
| Four choices | 46/262 | 51 labels, 131 + 131 |

The four-choice drawing has one real shared gate of the first arm. Other intended identifications are reflected only in the edge image. **Neither exact graph yet has a verified planar split.** Keep the two geometrically separating roles in view when rephasing the host; a route avoiding both host gates can restore a missing selector spoke instead.

Run `python check.py` with NetworkX and Python-SAT to verify the original host relation, both nine-donor arguments, both rotations, and the whole labelled projections.
