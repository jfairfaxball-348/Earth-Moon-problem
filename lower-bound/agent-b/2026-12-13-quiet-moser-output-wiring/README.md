# An actual NOR output feeds native quiet implications

The shared-reference Moser NOR tile from [Agent B #1200](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1200) has an actual slot output s equal to NOR of its two matches. In the related 15/68 shared-anchor NAND, remove one of the two real charge spokes. This gives a **15/67** negative slot with the exact seven ordinary-nine states other than 110: both old matches force the new slot to match. More importantly, one of its old flag pairs is now **genuinely opposite-isolated**. In the sheet of the removed charge the common anchor is isolated; in the other sheet its particular alias is isolated. This is an actual check on the labelled edges.

A child's isolated-page pair can be mounted on an existing output pair. Each sheet uses a vertex sum at just one active site. It does not require either endpoint pair to be cofacial in the parent tile. Align the colours on the two common labels by permuting a child witness. This yields actual output-to-input wiring, not just separately specified Boolean states.

The three certified examples are:
- **39/199**, two branches driven by the same NOR output: 57 exact projected states.
- **52/266**, three serial quiet-guard implications: 178 exact projected states.
- **52/266**, branched with opposite physical page orientations: 198 exact projected states.

Each guard step implements `input ∧ guard ⇒ output`, with no further local Boolean restriction. Their common reference really is the same vertex. The projected language of each tree follows by substituting these exact individual clauses and the NOR equation. This does not justify closing a cyclic return: a child slot restored as an edge can destroy its quiet input property on the same sheet. Keep that geometric caveat when designing an actual final edge.

Run `python -S replay.py` to verify the physical pages, source transformations/colouring exclusions, every assembly map and all allowed full nine-words. No lower-bound change.
