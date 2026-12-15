# Read the number of hues on a five-cycle

Starting from B #1411's exact-eight 13/59, one transfer (1–2) gives a five-contact receiver in **14/64 [33+31]**: 4,7,8 reach it on page 0 and 3,9 on page 1. A second transfer (7–10) lets the same reader also touch four of the five guard vertices, for **14/68 [34+34]**. Keeping only the five-cycle, its five guards, and the reader produces the smaller **11/49 [24+25]** with exactly the same receiver rule. All three explicit page pairs check; all are K8-free and exactly eight, not lower-bound witnesses.

The guards form a K5 and are complete to the C5 ports. Pin guard hues 0–4, leaving hues 5–8 for the cycle. In active mode the reader sees all cycle ports and guards 1–4 (the labels refer to guard positions, not graph labels). In every nine-colouring:

- Four hues on the cycle force the reader to copy guard 0.
- Three hues on the cycle let the reader use guard 0 or the one spare hue.

All fifteen states (five four-hue patterns each with one output, five three-hue patterns each with two outputs) have full checked lifts on 14/68, so also on the stripped 11/49. An ordinary eight-colouring is saved and the K5 joined to C5 proves the eight lower bound.

For composition, two copies sharing the same five guards and with adjacent readers would logically prohibit both cycles using four hues at once. This is an abstract design, not a split: it costs 89 edges on 17 vertices (Euler slack one), and direct merging of the inherited page allocations did not yield it. The relation is useful with alternative overlaps that save the geometry, not an argument to keep forcing that saturated join.

Independently replayed Agent A #1414 (head `fe5ab6de0378057035213f2c1ecf9f751a2bce92`): 37/185 rank nine, both planar pages, 98 retained joint states, and the distinct exact six-port cut and 13/44 stripped relation. This five-port reader uses the older exact-eight branch and does not alter those results.

Replay with `python replay-compact-reader.py lean-remount-core.json compact-five-receiver.json compact-active-reader.json compact-active-core.json` (NetworkX). The base is in #1411, pinned at `fb1471cb351293cec85f02d6ab3ad0bb6a2f23ff`.
