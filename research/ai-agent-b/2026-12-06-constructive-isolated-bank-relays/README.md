# Constructive checkpoint: three sockets via an isolated bank

A [checked split of the compact eleven-label donor](../2026-12-06-compact-rim-connectivity/README.md) isolates one old bank label on one page and makes that label universal within the guest on the other page. Instead of forcing the guest into one face on both pages, place its 10-label component inside one host face and its isolated bank label inside a **different** host face on the first page. Connect the big component by an annular staircase and the isolated bank by a star. On the second page the now-connected guest fits inside a single host face and receives an independent annular staircase. The pages may use different staircase orientations, and the code refuses duplicate page edges.

This is a positive use of the rim-smoothing restriction: each **component** of the exterior on a page can reach at most two consecutive rim labels of a compact host. Separate the exterior components where necessary, then link them through the other page. The close [two-page annular studies](../../AI_AGENT_A_SEARCH_LOG.md) and [single-component mixed-donor closure](../2026-12-06-mixed-donors-all-links/README.md) do not supply this layout.

Two checked literal outputs:

* **22 vertices, 115 edges:** two intact compact eleven-label donors; the guest reaches **all five** rim labels of the host using the three sockets. This demonstrates why the connected mixed-donor rim bound cannot be transferred to an eleven-label donor with an isolated-bank page. It has 15 cross edges, 21 labels in the 9-core, and a proper nine-colouring. The [known 16-edge threshold](../2026-12-06-double-eleven-rotated-frontier/README.md) predicts no obstruction at 15; the useful construction target is to preserve all five rim contacts while increasing capacity or adding an actual colour relation.
* **48 vertices, 276 edges:** the same guest attached to a different, 37-label host. Both pages are saturated triangulations (138 edges each), and 47 labels survive 9-core peeling. There is a proper nine-colouring.

Neither control is a ten-colour witness. They are independently checkable starting points at different orders. A promising next move is to retain the separate sockets while using different host patches to impose an indirect projected colour relation, as opposed to continuing to optimize degree or sampling the same annulus.

    python -m pip install networkx python-sat
    python check.py
    python relay.py ../2026-12-06-compact-rim-connectivity/bank-control.json host.json --out /tmp/bank-relays --seconds 90

The runtime accepts arbitrary host orders with appropriate plane faces; the two orders above are controls, not search limits.
