# Keep both actual collar edges and remove the singleton

A palette proof with just two adjacent protected probes. The right K8 occupies at least eight colours of a putative nine-word, so at least one probe uses a right colour. Each probe has a **real edge to the borrow**, ruling out the previously exceptional hue. For any other matched hue, either the corresponding right vertex touches the probe directly or all reserves touch it. In the second case neither the borrow nor any reserve can supply the probe hue, and all remaining donor vertices touch the probe. This contradicts the exact-nine donor. No third probe or extra unguarded labels are needed.

The earlier 47-label graphs can lose their singleton and genuinely retain the two collar edges. The two examples are exact **46/255** and **46/260** and have full proper-nine 59-label drawings (130+125 and 134+126), with the old private cross edge preserved. The two probes, the borrow and both collar edges are literal.

A native-frame construction also builds with optional mixed donor sizes:

| Exact original-label graph | Full physical proper-nine drawing | Donor plate orders |
| --- | --- | --- |
| **30/165** | **36 labels, 82 + 83 edges** | 12, 12 |
| 38/208 | 47 labels, 107 + 101 edges | 20, 12 |
| 46/254 | 58 labels, 125 + 129 edges | 20, 20 |

All target edges project bijectively and literal ten-words replay. The 30/165 target passes hereditary induced-density (188 forced triples), every edge has at least two common neighbours, and only the six reserves still have physical copies. **Its native original-label split remains unknown.** It is different from both Agent A's no-borrow frame and the closed 31/174 shapes.

A denser **30/167** comparison also has a 36-label proper-nine drawing, but cannot split on its original labels. It would require one spanning triangulation and one sheet one edge short. Each body is separated by five labels, with its probe joined inside the separator only to the common borrow. Thus all separator cycles lie on at most four labels, which cannot supply two edge-disjoint cycles. Completing the second sheet with one edge must therefore change both private-shore obstructions. A fill wholly inside one separator cannot serve the other (the separators share only the borrow), nor cross a private shore. So it must join the two private shores. Such an edge currently has at most the common borrow as a common neighbour, but a single fill in a spanning triangulation requires two distinct common neighbours. The replay verifies exactly these labelled boundary premises. Keep the sparser live construction, not this near-saturation control.

Run `python check.py` with NetworkX.
