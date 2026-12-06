# A disconnected compact pentagon page can isolate only a bank label

Let \(Q=K_6\vee C_5\) be the [eleven-label compact nine-critical control](../2026-12-06-eleven-label-nine-critical-control/README.md). In every decomposition of its edges into two planar pages, every rim label has positive degree on both. A bank label can be isolated: the literal split included here has 24 and 26 edges, isolates bank label 5 on the first page, and is independently checked.

Each page has at most 27 old edges, so both have at least 23. A disconnected planar graph on 11 labels with at least 23 edges must have a component of size ten and one isolated label. If no component has size ten, the maximal allocations are at most 21 edges in a nine-label component and one edge in the remaining two labels; all more balanced allocations yield less. Thus at most one page is disconnected (two such pages together would have at most 48 edges). If the isolated label is a bank, it is universal on the connected page.

## Exact rim proof

The five rim labels are equivalent under rotation, so force label 0 to be isolated on the first page. The first page must have 23 or 24 edges. The Boolean formula assigns all 50 edges to one of the pages. Static clauses exclude monochromatic copies of K5 and K3,3, and select the lexicographic minimum under transpositions that are actual old graph automorphisms fixing label 0. Additional clauses each forbid a literal nonplanar monochromatic subgraph. The auditor decodes and independently checks **all 35,210** such subgraphs with NetworkX, rebuilds the **47,113-clause** formula, and generates and checks its DRAT refutation.

    python -m pip install networkx python-sat
    python check.py /absolute/path/to/drat-trim

The binary receipt represents each cut as seven little-endian bytes: 50 low bits identify edges in lexicographic order and bit 50 identifies the page. The separately recorded first external refutation used Glucose; the replay uses CaDiCaL with independent drat-trim checking. The bank case needs no SAT solver: `python check.py /absolute/path/to/drat-trim --control-only` validates its two literal pages and nine-colouring. These results concern the intact control, not a donor with removed edges.
