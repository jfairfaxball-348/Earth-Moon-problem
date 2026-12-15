# A mixed exterior realizes all eight block signatures

Starting from [Agent A's 35/185 three-leaf quota](https://github.com/jfairfaxball-348/Earth-Moon-problem/tree/7dfcc1b7bd1495fc237556ad4fde0f8a2f162136/lower-bound/agent-a/2026-12-14-native-star-quota), keep every graph edge and add two actual nine-contact receivers, each in its own exterior component. Both only touch old board labels. The new **37/203** graph has pages **103+100**, is K8-free, and still needs exactly nine, via the inherited Hajós donor and a full proper nine-word. All three A quota stages (34/176, 35/185, 36/194) and the nominated fixed-aperture limit were independently replayed.

There are three independent extension tests for a proper old 31-site word: whether the high-degree star quota extends, whether singleton 35 extends, and whether singleton 36 extends. The certificate supplies a different proper old word for each of the **eight possible triples**, where 1 means blocked:

| Signature | Quota extensions | Choices at 35 | Choices at 36 |
|---|---:|---:|---:|
| 000 | 58 | 3 | 3 |
| 001 | 57 | 2 | 0 |
| 010 | 27 | 0 | 1 |
| 011 | 99 | 0 | 0 |
| 100 | 0 | 3 | 2 |
| 101 | 0 | 2 | 0 |
| 110 | 0 | 0 | 1 |
| 111 | 0 | 0 | 0 |

In particular each attachment blocks one word that both of the others permit; all three also block at least one common word and all three permit another. Unlike a bank of pure independent receivers, the first component has a degree-eleven pivot and actual comparison edges. Unlike the connected extension class, this exterior has three components. None of the finite word tests is a proof that the whole graph is non-nine-colourable.

The same base keeps eight contact slots per leaf and per pivot. The sampled face walks after the four-leaf stage gave no suitable detached nine-tap opening; backing up to the three-leaf stage opened two. This is a construction choice and not an exclusion of other splits.

Replay from this directory: `python replay-mixed-quota.py native-mixed-quota.json`.
