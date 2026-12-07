# Trade a nominal contact for a real cross-shore contact

In an [adjacent-rim 72-label frame](../2026-12-07-adjacent-rim-clones/README.md), the contact **15–64** can be removed without damaging the Ore frame, either complete donor, or any of the two guards' exclusion conditions. In a nine-colouring every frame vertex must still avoid both guard hues, which the eight-Ore frame cannot do. The smaller image has **417 edges**. Then add **40–50**, linking opposite shores of the original five-label separator. The resulting **418-edge** graph still needs ten colours, and an explicit word shows that ten suffice.

The 417-edge image has an **88-label** proper-nine drawing on pages **208 + 209**. The 418-edge image has an **87-label** proper-nine drawing on pages **200 + 218**. The verifier replays the colour argument structurally, not by interpreting a capped solver run. It independently checks both physical pages, both upper colour words, the exact edge replacement, and the old separator. A full two-page split of either 72-label image is still unverified.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-rim-bridge-contact-replacement/check.py
