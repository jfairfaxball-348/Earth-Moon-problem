# Protected planar face meshes with surviving new vertices

Start from literal two-page roots of orders 21, 38 and 39. In each page, independently grow a mesh by adding a new vertex inside a chosen simple face and joining it to that face's boundary. Only the new labels may move when the second page is aligned with the first. All old labels, contacts and page assignments stay fixed. A contact that occurs in both new pages is retained once on page 1.

The bounded run proposed **10,857** pairs. A task is passed to the colouring oracle only if at least two new vertices survive iterative degree-below-nine peeling while keeping the old root intact. Of the **3,493** such evaluated layouts, **2,463** received new proper nine-colourings and **1,030** were covered by already checked palettes. These are observed run counts, not exhaustive coverage of any family.

The archive independently reconstructs the two labelled page insertions, frozen old edges, new-label alignment, duplicates, surviving core and literal colouring on **10** sampled representatives. Strongest saved survivors per root represented:

| Fixed root order | Order before peeling | Order after peeling | New vertices surviving | Edges after peeling |
| ---: | ---: | ---: | ---: | ---: |
| 21 | 43 | 23 | 2 | 117 |
| 38 | 56 | 41 | 3 | 220 |
| 39 | 58 | 48 | 9 | 218 |

Unlike a tree-like one-vertex attachment, the retained new vertices cannot be dismissed one by one just by degree below nine. The actual saved graphs nevertheless have proper nine-colourings. This construction is separate from the earlier fixed-label alignments and fixed-planar-page old-edge transfers. No ten-colour witness follows.

    python -m pip install networkx
    python check.py meshes.json.gz
