# Physical paired-palette gates

All three graphs are finite simple biplanar graphs. Each has two explicit planar rotations and a real clique among its light ports. In nine colours they implement precisely “at least one marked pair disagrees,” on 2, 3, and 4 marked pairs respectively. The graphs themselves admit nine colours; this is an interface, not an Earth–Moon witness.

| pairs | receiver | vertices | edges | boundary equality partitions checked | forbidden |
|---:|---:|---:|---:|---:|---:|
| 2 | K8 | 12 | 45 | 10 | 1 |
| 3 | K7 | 13 | 45 | 77 | 1 |
| 4 | K6 | 14 | 45 | 799 | 1 |

Each receiver vertex hits exactly one port per pair. The incidence rows include the all-heavy choice and each single flip. Write t for the number of pairs and k = 10 - t for the receiver size. Every receiver list has at least k-1 colours. Hall's condition fails precisely if all k lists are the same (k-1)-set. Equality of the excluded-colour sets at the all-heavy choice and its single flips then forces the heavy and light port in every pair to agree. Conversely, if all pairs agree, the literal light clique makes the t excluded colours distinct; every receiver list is the same (k-1)-set. The truth table is independently enumerated by boundary partitions and bipartite matching.

For the geometric construction the light spokes are all in one page. A light port has just one receiver spoke, so moving a spoke onto that page is a leaf attachment. The other page may carry the entire light clique, on vertices isolated in that page before the addition. A host that supplies the contradictory equality patterns still needs a genuine compatible four-, six- or eight-port mounting; an abstract identification is not a certificate.

Run `python verify.py` in this directory. No third-party package is required.
