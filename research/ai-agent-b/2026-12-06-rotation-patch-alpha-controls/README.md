# Rotation patches improve the low-independence donor controls

The earlier [literal donor study](../2026-12-06-cross-agent-alpha-experiments/README.md) saved labelled planar pages with 32 independent four-sets at order 27 and 151 at order 28. Altering the rotations in both pages, rather than only permuting one fixed donor, improves these particular starting populations:

| Order | Previous independent four-sets | Checked new count | Colours in the archived proper palette |
| ---: | ---: | ---: | ---: |
| 27 | 32 | 17 | 9 |
| 28 | 151 | 80 | 9 |

A patch removes diagonals joining neighbouring faces, then explores new cofacial contacts in the merged region. Alternating chains reuse a contact previously assigned to the other page. Neither move licenses simultaneous edges without checking the resulting pages. The archive retains the labelled final pages and, for selected patch controls, the exact restart pages and edit path. The replay checks the actual resulting pages, verifies the proper palettes, and counts all independent four-sets directly. It also checks the minimum anchored-triple count for the patched order-27 control.

The dense order-68 control has **394 edges**, minimum degree nine and a literal proper **eight**-colouring. That dense control is a counterexample to treating a full degree-nine core as a sign the graph needs nine colours. 
These are sampled constructive controls with some workable new edits, not an exclusion of any larger family. At order 28 the independent-four score is only a ranking feature: [rStation paper 112, Theorem 1 and Corollary 2](https://rstation.ai/problems/earth_moon/papers/112) report an obstruction to independence number at most three for all biplanar graphs of order at least 28. The archive does not replay that external result. No saved control proves ten colours necessary.

    python -m pip install networkx
    python check.py controls.json.gz
