# A finite palette cover for 434 observed new-graft motifs

Keep all 193 edges on the labelled order-38 root. Use any number of grafts from this specified catalogue of 434 old-contact patterns. Each graft is either one new label or a new edge between two labels; there are no edges between grafts. The patterns came from literal planar controls in the adjacent-pair, matching and three-label runs, across multiple old splits. The present theorem does not need to assume that grafts from different controls can be drawn together.

**Any biplanar graph assembled from this catalogue remains nine-colourable**, under arbitrary page assignments, with repeated copies allowed. This is not a claim about unrecorded matching motifs or general connected new subgraphs.

Peel any new label of total degree at most eight. If a pair loses a vertex, an endpoint which still has at least nine old neighbours appears as an isolated motif in the catalogue. In the remaining graph, if r labels are new and t edges join them, at least 9r−t edges meet them, while the two planar budgets allow at most 6r+23. Thus 3r−t≤23: an isolated motif costs three units, a pair costs five.

For each old palette and motif, compute the lists of colours absent from its old contacts. A singleton blocks the palette only if its list is empty. A pair blocks it only if one list is empty or both fit a common singleton. Each motif therefore blocks a definite subset of the 153 literal old palettes. The pure-Python replay proves that no combination of motifs costing at most 23 can cover all of those palettes. It branches on an uncovered palette and retains all candidate blockers for it. A dominated blocking subset can be replaced by a larger subset at no higher cost without making coverage harder; this only strengthens the exclusion. Hence there is a common usable old palette for the remaining motifs, which can be coloured separately before restoring the peeled vertices.

    python check.py evidence.json.gz ../2026-12-06-all-drawing-single-stars38/full.json.gz
