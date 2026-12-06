# All three-edge cone repairs on labelled root 01 are excluded

Delete any three original edges, insert any three original nonedges,
and add a universal vertex to the labelled 21-vertex, 99-edge root 01.
The resulting 22-vertex graph is never both biplanar and ten-chromatic.
The pages may be reassigned arbitrarily. This closes the full
three-replacement scope on this root, not merely the saved frontier.
The corresponding root 00 scope remains open.

A biplanar cone in this scope would be saturated. The ordinary
CNF therefore imposes a triangular two-cover, the necessary
degree and cut bounds, and the exclusion of any old eight-clique
(which would become a nonbiplanar nine-clique). The complete
[insertion prefilter](../2026-12-06-three-switch-external/README.md)
leaves 44,434 addition triples and records their mandatory removals.

The new palette clauses use the fixed old two-vertex cut.
A palette determines at most two anchor colours on the two
sides. A crossing edge whose two ends use the same anchor
colour cannot be repaired by relabelling. But the at most
three other crossing edges impose at most three forbidden
free-colour matches. There are at least six freely permutable
colour names: under a uniformly chosen permutation the
probability of any forbidden match is less than one, by the
union bound. Thus if the internal palette is proper and there
are no forced anchor conflicts, the chosen old graph is
eight-colourable. Its cone is nine-colourable. The clause
requires an internal or forced anchor conflict, not merely
a collision under one fixed permutation.

The archive supplies 1,755 labelled palettes and 103 necessary
cut clauses. The independently reconstructed ordinary formula
has 21,181 variables and 241,896 clauses. Glucose produced a
DRAT proof, and the external checker reported **s VERIFIED**.
No timeout is used as evidence.

## Replay

```sh
python3 predeck.py ./retained.tsv
gzip -dc ledger.json.gz > ./ledger.json
# Needs python-sat and a built drat-trim executable.
python3 replay.py --ledger ./ledger.json --predeck ./retained.tsv \
    --checker /path/to/drat-trim --out ./proof
```
