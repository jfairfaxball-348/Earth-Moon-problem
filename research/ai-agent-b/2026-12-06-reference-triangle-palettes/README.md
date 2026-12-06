# All reference-drawing triangle page patterns preserve nine colours

Fix the reference pair of old pages and retain all 193 old edges. Add a triangle of new vertices, allowing arbitrary old contacts subject to each connected component of the new edges on a page using one of that page's certified old faces. The proof covers every assignment of the triangle edges to the two pages (four classes up to rotation or reflection without exchanging pages).

The universal two-list old palette alone handles three patterns. In the fourth, there is an actual planar control for which it leaves exactly the same two colours at all three new vertices. That control has a proper nine-colouring under a different literal old palette. The fourth proof uses this extra palette as well: it rules out a graph defeating **both** palettes. The exact adaptive guard calculates all reachable next colours from each possible first colour, and prohibits a complete cycle assignment in which the last colour differs from the first. This is an exact list-colourability test for a named palette, not a heuristic clique test.

All four formulas were reconstructed with checked nonplanar geometric cuts and independently verified with DRAT. The compact receipt retains the proof digests; the verifier regenerates proofs. There is no claim for arbitrary tree branches when the extra palette is needed, multiple new triangle components, other old rotations, or old-edge deletions.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-exact-two-face-stars/certificate.json.gz ../2026-12-06-unbounded-forest-fixed-drawings/palette.json /path/to/drat-trim --out patterns --verify --complete-three
