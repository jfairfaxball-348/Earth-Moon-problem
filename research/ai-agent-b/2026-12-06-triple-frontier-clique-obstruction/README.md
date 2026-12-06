# The 269 saved three-edge cone leads contain literal (K_9)

Every labelled graph in the saved frontier on roots 00 and 01
contains eight pairwise adjacent old vertices. The universal
apex is adjacent to all eight, so their cone contains literal
(K_9) and cannot be biplanar. This uses the
[planar-complement theorem of Battle, Harary and Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7).
Biplanarity is hereditary.

This closes the specific saved frontier, including all 138 cases
previously held for geometry (133 had remained unclosed after
five additional proof replays), and the other saved aliases and
cuts. It does not close the space of every three-edge repair.
In the new search, an old (K_8) is rejected directly; rejecting
only an old (K_9) would miss the clique formed with the apex.

| Root | Held for further geometry | Alias | Previous literal obstruction | Total |
| --- | ---: | ---: | ---: | ---: |
| 00 | 22 | 9 | 18 | 49 |
| 01 | 116 | 70 | 34 | 220 |

Run `python3 verify.py`. The standard-library checker reconstructs
each graph from its original 99 labelled old edges, three
specified deletions and additions, verifies all 28 edges on the
eight named labels, and checks the complete recorded count.
