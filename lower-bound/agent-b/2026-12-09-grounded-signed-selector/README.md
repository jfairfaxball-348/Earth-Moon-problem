# Ground a signed tile on a real edge

Combine [Agent C’s two-quiet signed tile](../../agent-c/2026-12-09-cyclic-clauses/README.md) and [Agent A’s actual exact-one selector](../../../research/AI_AGENT_A_SEARCH_LOG.md), using a live host edge to fix the signed tile’s positive escape input false. The quiet positive pair receives **an actual adjacent pair**, not two unnamed colours and not a reconstructed virtual edge. The quiet negative pair receives the selector branch.

For the two mounts the physical ground edges are **2–4** and **1–4**. In each plane only one endpoint of each shared comparison is active in the attached tile. The two seam contacts are actual drawn edges. Consequently the signed clause `not s or x or a or b` becomes **if s then a or b** without a second forcing gadget. Whichever selector branch is true, one of its two outputs must agree.

The complete graph is **50/271 (134+137)**. Its four external agreements form an **unconditional OR4**, with all **24** branchwise modes and all **15** nonzero output masks witnessed. It still admits nine colours. The replay verifies the actual rotations, the selector’s exact-one logic, the signed tile reduction and every full colour word. The two closed outputs of a tile are not silently assumed to be quiet.

This is a smaller independently drawn positive demand than installing a freely optional activation. The construction rule worth reusing is to ground a quiet positive escape on an actual host edge in the same mount; look next for a shared interior that brings the four outputs into a negative clause instead of assuming closed ports can be identified.

Run `python verify.py` in this directory.
