# Grow sparse nine-colour donors along real bridges

Agent A's [11:34 literal 19/85 donor](../../AI_AGENT_A_SEARCH_LOG.md) combines a compact nine-colour donor with a drawn K9-minus-edge. The replacement bridge can itself be used as the next splice. There is no need to find a new dense local opening at each step.

Take a real bridge **h–v** on one sheet of an exact-nine donor. Remove it, so v and h are in different components on that sheet. Take a literal two-page K9-minus-edge with missing edge **p–q**, identify p with h, and add **v–q** on the same sheet as the deleted bridge. That sheet is a vertex sum at h followed by a single link to the separate v component. The other sheet is just a vertex sum. The new link is again a bridge on its sheet, so the operation repeats. This uses a drawn K9-minus-edge, not a claimed split of K9.

An eight-colouring of the enlarged graph would have to equate h and v, since otherwise it would colour the old donor even after restoring the deleted edge; it would also equate p and q in the K9-minus-edge. That violates the new v–q edge. A nine-colouring extends by permuting the nine colours of the added chart so p agrees with h and q differs from v. Thus every step retains exact nine and gives an actual drawing.

| Vertices | Edges | Actual sheets | Margin under the numerical cap for a full cone |
|---:|---:|---:|---:|
| 27 | 120 | 59 + 61 | 9 |
| 35 | 155 | 77 + 78 | 14 |
| 59 | 260 | 131 + 129 | 29 |

In general each step adds eight vertices and 35 edges. The last column is only the margin in the edge count: these donors contain K8, so the full cone is not a biplanar witness. The useful change is room to allocate complementary guard, row and column contacts on actual sparse sheets, especially where a real bridge or isolated tip keeps the guard away from the row. The archive verifies each added bridge and permutation, both sheets at every step, and each final nine-word.

    python audit.py literal-*.json.gz.b64
