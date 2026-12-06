# Expand a signed colour clause without losing either planar page

A flag is 1 when two marked vertices share a colour. Start with a physical negative clause on disjoint pairs: not all the flags may be 1, and every other assignment extends to a nine-colouring. Attach a fresh positive three-flag tile to **each** pair. The tile has a designated seam whose opposite endpoints are isolated on opposite sheets, so the join on each sheet is only a one-vertex sum. The attachments can all be made independently, even if none of the host pairs is on a common face.

If all new exterior bits were 0, the positive tiles would force all old bits to 1, which the host forbids. Conversely, if any outgoing block has a 1, choose its seam to be 0 and allow the other seams to be 1 as needed. The host and each child then give compatible local colourings. Permuting each child's nine colour names aligns its seam colours without changing any flag. This constructs an actual colouring for **every** other assignment. The dual step attaches isolated negative tiles to every flag of a positive host and forbids exactly the all-1 outgoing assignment.

Each step changes the sign and doubles the number of exterior flags while preserving both planar pages. This iterates without a limit on order. There is no enumeration of the exponentially many assignments in the argument: the verifier implements the constructive lifting rule and exercises all the single-defect inputs.

| Starting clause | Successive actual orders | Exterior flag counts |
| --- | --- | --- |
| Split-clique clause distilled from [Agent A's K8 carrier and its routed terminal](../2026-12-06-seven-anchor-terminal/README.md) | 46, 134, 262 | 8, 16, 32 |
| [Five-flag cycle-bank lift](../2026-12-06-critical-bank-split-lift/README.md) | 73, 183, 343 | 10, 20, 40 |

The 343-label example has 1,654 edges and a checked proper nine-colouring for every allowed flag pattern by the rule above. These are physically drawable routing and logic components, not ten-colour Earth–Moon witnesses.

    python -m pip install networkx
    python check.py --emit /tmp/signed-graphs
    python check.py --depth 4 --emit /tmp/signed-deeper
