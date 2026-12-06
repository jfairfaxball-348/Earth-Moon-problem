# Two complete degree-guided alignments on a dense order-68 pair

This is a different fixed donor pair from the earlier 362,880-permutation shared graft orbit. The archived input has 68 labels, 349 edges, minimum degree nine, disjoint planar pages and a proper **eight**-colouring. It was preserved by the degree-balanced cross-donor search. A large nine-core is a useful filter, not evidence of chromatic number nine.

Page 1 stays fixed in both tests. Only the eight named labels of page 2 move; the other 60 labels stay fixed. Any duplicate edge is retained once on page 1. The chosen groups are:

| Group | Labels, in enumeration order | Proper nine-colourings cover | Unresolved / pending |
| --- | --- | ---: | ---: |
| Largest page-2 degrees among first-page degree at most five | 65, 47, 4, 30, 52, 50, 35, 13 | 40,320 | 0 / 0 |
| Largest total degrees, breaking ties by larger smaller page degree | 65, 47, 24, 54, 4, 42, 7, 30 | 40,320 | 0 / 0 |

The shared checker verified both exact prefix receipts. A separate literal replay enumerates each permutation and checks its assigned colours against both actual relabelled pages, without using the prefix envelope. The table counts labelled permutations **within** each orbit, not distinct unions across both. It makes no claim about other orders, donor pages, labels, or further edge insertions. No ten-colour witness follows.

    python -m pip install networkx
    python check.py alignments.json.gz

The bundle contains the two literal source pages, archived known palette, and both complete receipts on that ordered donor digest.
