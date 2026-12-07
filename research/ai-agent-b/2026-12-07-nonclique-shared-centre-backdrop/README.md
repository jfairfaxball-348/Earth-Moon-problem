# Shared-centre shells with a nonclique eight-colour regulator

Keep [Agent A's shared-centre overlap](../AI_AGENT_A_SEARCH_LOG.md), but replace the regulator clique by (K_5\vee C_5), which needs eight colours without containing an eight-clique. Choose one guard from its five-clique. Every other regulator label sees both shared centres; the guard instead sees all four private flag leaves. Thus every repeated flag pair still sees every regulator colour. Two equalities would have to use the same spare colour in a nine-colouring, and the real conflicts between the shells still prevent that.

This gives a different route for building the backbone. The nine non-guard regulator labels together with the two shared centres already form a drawable (K_6\vee C_5). Place the guard against that real drawing, with no contact to either centre, then dock the overlapping shell pieces. This uses one exceptional guard that misses **both** centres, rather than two exceptional clique vertices that miss one centre each. The guard's additional attachments use certified planar pages, with copied positions only where identifications remain open.

- The **32-vertex, 147-edge drawing** has planar layers 74 + 73 and a nine-colouring. Its exact-ten image has 27 labels, one shared interior anchor and a real regulator-to-leaf contact.
- The **33-vertex, 149-edge drawing** has planar layers 75 + 74 and a nine-colouring. Its 28-label exact-ten image has an extra real regulator-to-leaf contact. That link joins the old two sides after removing the guard and the shared centres.

The checker verifies the complete labelled images, the original marked-pair conflicts, the nonclique regulator and both colour words. The ten-colour images are **not claimed biplanar**.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-nonclique-shared-centre-backdrop/check.py
