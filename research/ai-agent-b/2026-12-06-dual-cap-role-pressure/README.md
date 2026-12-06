# Keep both nonredundant caps and remove a whole port partition

[Agent A's two-cap control](../../AI_AGENT_A_SEARCH_LOG.md) has 73 labels, two verified planar pages and a proper nine-colouring. Each cap is a triangle complete to seven designated labels. In any nine-colouring each set of seven therefore uses at most six colours. Here we preserve **all 48 cap edges and all 200 edges of its four compact nine-critical donors** while rebuilding other polygons in the actual pages.

The included graph still has **213 edges on each page, minimum degree nine and a proper nine-colouring**. There is a particular six-colour partition on its first cap which a supplied literal colouring realizes on Agent A's parent graph. That partition has exactly one equal pair; all five other ports have different colours, distinct from the pair. On the rebuilt graph the same partition is impossible, even allowing every possible palette name and without fixing the second cap's partition. The independent DRAT check conditions only the first cap. This is a genuine added restriction on the colours of the host, not a claim that two independently feasible partitions have become mutually exclusive, and not a ten-colour witness.

    python -m pip install networkx python-sat
    python check.py /absolute/path/to/drat-trim

The receipt records the broader constructive attempt. The audited case checks all fixed cap and donor edges, both literal planar pages, the before/after proper palettes, and a new full-graph refutation of the specified partition.
