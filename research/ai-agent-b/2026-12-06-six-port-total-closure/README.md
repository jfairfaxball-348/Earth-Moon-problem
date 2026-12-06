# Complete six-port closure on two labelled roots

For each of the specified 21- and 33-vertex roots, choose up to six
original labels, add arbitrary edges with both ends among those labels,
then delete arbitrary edges or vertices. **Every resulting biplanar
graph is nine-colourable.** There are no unresolved six-sets on these
two roots. This closes the 163 outstanding order-33 scopes in the
previous reduction and completes the independent order-21 census.

| Order | Six-sets | Full-clique rainbow palette | Literal subgraph cover | Relabelled cover |
| ---: | ---: | ---: | ---: | ---: |
| 21 | 54,264 | 53,342 | 372 | 550 |
| 33 | 1,107,568 | 1,107,383 | 151 | 34 |

The roots are the same labelled edge sets as in the
[five-port certificate](../2026-12-06-five-port-k9free-closure/README.md).
The order-33 root is the 176-edge
[dense bank control](../2026-12-06-varied-bank-planar-controls/README.md).

For a rainbow six-set, a proper old nine-colouring is proper even after
the whole port clique is added. Otherwise, an archived labelled host or
its relabelling contains the completed augmentation. A graph containing
a literal K9 cannot be biplanar, by the
[planar-complement theorem of Battle, Harary and Kodama](https://doi.org/10.1090/S0002-9904-1962-10850-7)
and heredity. The verifier branches on a deleted edge from a surviving
literal K9, until an explicitly listed nine-colour palette is proper
on the remaining edges. Branches stand for all further deletions:
restrictions of a proper palette remain proper. Thus the proof covers
partial fills and nonplanar intermediate hosts as well as full cliques.
Port sets of size below six extend to a six-set.

Replay with only the Python standard library:
```sh
python3 verify.py order21.json.gz
python3 verify.py order33.json.gz
```

The 372 host certificates are independent of the search solver.
This does not cover other roots, new vertices, or edits whose inserted
edges cannot be supported on six original labels.
