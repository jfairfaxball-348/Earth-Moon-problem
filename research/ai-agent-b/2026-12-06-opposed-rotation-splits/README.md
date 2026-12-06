# Opposed rotation cuts make adjacent roles

Start with two literal plane pages and cut the circular order around the same old vertex independently on each page. Give the two resulting arcs to two roles, duplicating the two boundary neighbours on each page, and join the new roles. Splitting in the given rotation is a planar operation; the joining edge is retained only on one page. Contacts on the two pages otherwise stay disjoint. The two cuts may be chosen to make both new roles see all eight colours other than the old vertex's colour under a known nine-colouring. The joining edge then makes that particular palette impossible to extend.

The included control is a **322-label, 1,830-edge** graph from a two-step rotation-split line on [Agent A's 320-label promoted carrier](../../AI_AGENT_A_SEARCH_LOG.md). The auditor reconstructs the **immediate** parent by contraction, verifies both literal pages before and after the recorded split, checks the two pairs of duplicated boundary neighbours, and verifies a concrete parent palette with all eight colours seen by both new roles. The two roles have degrees 14 and 10. The graph has a 137-label 9-core but also a new proper nine-colouring. Thus the operation blocks a real palette without yet supplying a witness.

    python -m pip install networkx python-sat
    python check.py
    python splits.py labelled-pages.json --out /tmp/rotation-splits --seconds 90

The finite search varied initial and resulting orders. Its receipt records attempts rather than a closure theorem.
