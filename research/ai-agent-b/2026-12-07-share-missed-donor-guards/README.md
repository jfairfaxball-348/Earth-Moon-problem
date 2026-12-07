# Share missed donor guards across different shells

In the [three-connected, 45-label exact-ten spare filter](../2026-12-07-two-indirect-spare-supports/README.md), two different donors may pay for contacts to the same regulators. Identify two of their missed labels and own each repeated edge only once. Then repeat on another pair of missed labels. The two seams save two and three edge images respectively; each shares two actual regulator contacts.

The exact target becomes **43 labels, 246 edges**, with vertex connectivity **four**. A nine-colouring would pull back to the original 45-label exact-ten target; an explicit proper ten-colouring of the new image supplies the upper bound. The actual drawing has **50 labels** and two disjoint planar pages of **123 edges each**. It still has a proper nine-colouring, and the exact-ten image still needs a planar split.

This reuses paid regulator edges while giving different shell interiors common support. The checker replays the two same-colour identifications and the entire labelled lift.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-share-missed-donor-guards/check.py
