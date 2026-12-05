# Edge-exchange neighbourhoods of five ten-colour cores

The seeds are the five edge-critical graphs from the
[one-fill checkpoint](../2026-12-05-one-fill/): leads 0, 3, 12, 13
and the common 18-vertex core. No Earth–Moon witness is claimed.

## Every single exchange fails

Delete one original edge and insert one original nonedge. All
**95,440 labelled exchanges** across the five seeds admit an
explicit nine-colouring. This is complete for these seeds.
For a fixed removed edge, a proper nine-colouring of the graph
after deletion verifies **every** insertion whose two endpoints
get different colours. The archive stores 2,730 colourings
whose coverage is checked directly; no solver is needed for
this part.

## Two exchanges give new exact-ten graphs

For every pair of original edges, use the single-deletion
colourings as initial constraints on the two insertions.
An insertion pair must block every reported colouring.
Reusing further colourings of each two-edge-deleted graph
shrinks those lists again.

This sweep retained seven pairwise nonisomorphic exact-ten
graphs beyond the known seeds and immediate literal exclusions.
For leads **E0** and **E1** ((n=24,m=131) in each), the one-fill
model rules out every geometry case: 38 and 43 explicit fill
orbits respectively. Thus neither of the two 24-vertex graphs
can be split into two planar layers. The other five retained
graphs ((n=26,m=142)) are colour certificates, **not** claimed
to be biplanar or ruled out here.

This is not a complete exclusion of the two-exchange
neighbourhood: 107 individual insertion-pair colour checks
were unresolved in the bounded sweep.

## Replay

```sh
python3 replay_single.py single_exchange_evidence.json.gz
python3 -m pip install networkx python-sat
python3 replay_double.py single_exchange_evidence.json.gz double_exchange_leads.json.gz
```

The two-exchange replay uses the independent fixed-fill model from
the sibling one-fill checkpoint. A timeout does not count as
an exclusion.

Follow-on: [five residual exact-ten graphs, with RX1 ruled out](../2026-12-05-residual-two-exchanges/README.md).
