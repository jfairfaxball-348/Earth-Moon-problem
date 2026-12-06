# Six shared roles, but not one common face on both pages

Put the guest's large component into a first-page face of the host and identify the chosen boundary labels. The guest's bank label is isolated on that page, so it can instead be identified with a host label **outside that face**. On the second page choose one face through all the role labels, and match their cyclic orders as usual. This differs from the [six/seven-port single-face gluing method](../2026-12-06-constructive-multiport-grafts/README.md) and from the [separate-bank contacts without identification](../2026-12-06-constructive-isolated-bank-relays/README.md).

The checked example joins an 11-label isolated-bank guest to [Agent A’s actual 320-label carrier](../../AI_AGENT_A_SEARCH_LOG.md), identifying six labels. The result is **325 vertices, 1,846 edges**, with 926 and 920 edges on the two verified planar pages and 104 labels in its 9-core. It has a proper nine-colouring. The host and guest allow 27 and 11 projected partitions on the six shared roles; six agree, exactly what the combined port-induced edge sets permit. So the asymmetric socket is real but still needs a constrained palette to become a forcing gadget.

    python -m pip install networkx python-sat
    python check.py
    python overlap.py ../2026-12-06-compact-rim-connectivity/bank-control.json host.json --out /tmp/asymmetric --seconds 90

The auditor checks both disk boundaries, both complete page edge sets, the absence of the bank from the first socket, the literal colouring, and the exact projected patterns. This is not a ten-colour witness.
