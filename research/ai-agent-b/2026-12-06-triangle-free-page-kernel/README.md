# A ten-label reduction for triangle-free growth on each page

Keep the old 38-label, 193-edge root and one of its 163 certified paired sphere rotations. Allow any number of new labels and arbitrary contacts respecting those fixed drawings. If the new-induced graph on **each individual page** is triangle-free, any extension requiring ten colours has a subextension with **at most ten new labels**. In 152 of the drawings the corresponding cap is nine or less. The reduced graph retains every old edge and its actual page assignment. Combined new triangles crossing the two pages are allowed under this hypothesis, and arbitrary combined bipartite growth is included. This reduces the search, not the colour bound: the finite family is not claimed closed.

## General inequality

Let the fixed old piece have n labels and m edges, two connected old pages, slack s=6n−12−m, and h nontriangular old faces in the two rotations counted together. Iteratively delete any new label of total degree at most eight. A nine-colouring of the final graph restores those labels in reverse order. Write r for the remaining new size and t for the number of edges among those labels. If r>0 and all their degrees are at least nine, at least 9r−t edges meet them. The combined final Euler deficit is therefore at most s−3r+t.

On page j let e_j and c_j be the number of new-new edges and connected components of the new-induced page graph, including isolated new labels, and put b_j=e_j−r+c_j. At most c_j old faces are occupied on that page, so across the pages unoccupied old faces force deficit at least h−c_1−c_2.

An occupied old face is an open disk before inserting new labels. The drawing of its new-induced components has exactly its cycle rank many bounded faces inside that disk, including faces with nested components on their boundaries. An edge from a new vertex to an old label cannot traverse one of these bounded faces and then leave it without meeting its boundary; no old label lies inside or on such a new-only boundary. Thus adding old contacts does not remove these bounded faces. If the new-induced page has girth at least g_j, each such bounded face has boundary length at least g_j, since its boundary contains a cycle. Let Phi_j be the sum of their face-length excesses over three; then Phi_j≥(g_j−3)b_j. On a forest use b_j=Phi_j=0. This is an additional deficit, distinct from unoccupied old faces. If the whole augmented page is disconnected, adding a bridge across a face to join two components leaves the face count unchanged and only increases that face's length; such bridges can avoid every unoccupied old face. The connected augmentation and the Euler face-excess identity justify the same lower bound for the original page.

Combining the bounds with c_1+c_2=2r−t+b_1+b_2 gives

    r + (Phi_1−b_1) + (Phi_2−b_2) ≤ s−h.

In particular r + Σ (g_j−4)b_j ≤ s−h, omitting the term when b_j=0. With both new pages triangle-free this yields r≤s−h. In the order-38 atlas s=23 and h≥13. The caps 7, 8, 9, and 10 occur on 14, 71, 67, and 11 fixed drawings respectively.

This relies on keeping the specified old rotations. If arbitrary re-embedding is allowed, no bound on h across those other rotations is assumed.

    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz
