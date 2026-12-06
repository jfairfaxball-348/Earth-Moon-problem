# Two positively constrained families in one planar-pair drawing

Start with two physical binary NANDs. Attach isolated-seam positive wings independently to each root, so each family has to realise at least one equality among its own outgoing pairs. Then make choices from **different** families compete: identify one endpoint from each selected flag and draw an edge between their remaining endpoints. They cannot both be equal, because that edge would then have same-coloured endpoints.

- The **53-vertex, 254-edge** example has six choices in one family and eight in the other. Two real contacts forbid the same left choice against two distinct right choices. Every other combination of exactly one choice from each side has a literal whole-graph nine-colouring: **46 of 48**.
- The **54-vertex, 251-edge** example has eight choices on each side. Two disjoint cross exclusions leave **62 of 64** single-choice pairs, each verified by a literal colouring.

The actual operations maintain both planar pages. These examples do not assert a complete projection on colourings that activate several choices in one family. They give a way to build negative constraints **across two genuinely required positive families**, rather than only between alternatives inside one clause. Neither graph is a ten-colour witness.

    python -m pip install networkx
    python check.py
