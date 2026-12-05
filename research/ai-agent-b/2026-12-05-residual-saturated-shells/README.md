# Two more exact-ten graphs excluded by saturated triangle-free shells

The [residual two-edge exchanges](../2026-12-05-residual-two-exchanges/README.md)
supplied five labelled 26-vertex, 142-edge graphs of chromatic number ten.
This checkpoint rules out RX0 and RX4 as biplanar. Both contain
spanning triangle-free shells with 96 edges, so the
[saturated-shell quadrangulation argument](../2026-12-05-E4-saturated-shell/README.md)
applies unchanged.

| Graph | Complete label profiles before page symmetry | Remaining quadrangulation models | Result |
| --- | ---: | ---: | --- |
| RX0 | 16,716 | 40 | All infeasible |
| RX4 | 16,124 | 33 | All infeasible |

The labelled shells are included, and the replay rechecks the
label profile coverage and every remaining model. Two other
graphs in this residual family, RX2 and RX3, still have
unsettled geometry. RX1 was ruled out separately.

With Python, NetworkX and python-sat, run from this directory:

```sh
python3 verify.py
```

A solver timeout is not a proof.
