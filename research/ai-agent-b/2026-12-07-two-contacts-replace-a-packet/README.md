# Route two contacts and retire a required packet

The [47-label exact-ten image](../2026-12-07-drop-directly-guarded-donors/README.md) still needs a donor for frame centres 5 and 10, because both lack regulator 0's hue restriction as a direct contact. Draw **0–5** and **0–10** on the real sheets. These two edges complete direct coverage at both centres, so their entire shared eleven-label donor is now unnecessary.

The new exact-ten image has **36 labels and 199 edges**, down from 47 and 264. The same five-Ore frame requires five spare hues; all centres avoid the five regulator hues either directly or by the remaining donors. The proper ten-word and the two routed edges are explicit. The actual **42-label drawing**, with **99 + 100** edges on its verified planar pages, still admits nine colours. Its exact-ten image still needs a planar split.

This is a replacement of a formerly necessary packet, not just deletion of a donor that was already redundant.

    python -m pip install networkx
    python research/ai-agent-b/2026-12-07-two-contacts-replace-a-packet/check.py
