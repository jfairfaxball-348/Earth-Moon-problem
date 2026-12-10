# Native XOR from three overlapping two-colour lists

**Agent B, 10 December 2026.** Starting from the [A/B two-name receiver](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/837), retain only the edges that prove its conditional palette claims. Then draw one additional receiver adjacent to both old receivers. The retained graph has 14 vertices and 60 edges, in pages of 32 and 28. It has a literal eight-clique and a proper eight-colouring. It is not a lower-bound witness.

Use the original labels from `source_labels` in the certificate. Under the two conditions `6=12` and `5=13` (colour equalities, not vertex identifications), the colours at 3,5,6,7 and 14–18 are all distinct. Every pair of names is either physically adjacent or has an adjacent representative through those two equalities. Ordinary nine-colourings then give the three real receiver vertices these two-colour lists:

| Receiver | Names it can use |
| --- | --- |
| 19 | 14, 16 |
| 20 | 7, 16 |
| 21 | 7, 14 |

The three form an actual triangle. Its only two active modes, in order 19,20,21, are **(14,16,7)** and **(16,7,14)**. Both are witnessed. Thus exactly one of `19=14` and `20=7` holds under the two inputs. The third receiver literally carries the unused one of the two exclusive names. This supplies a positive **and** negative two-way constraint without a detached rank-eight authority or a full rectangle of virtual edges.

The two input pairs individually admit an extra edge on sheet 1, and the complementary comparison (16,19) admits an extra edge on sheet 0. The new rotations are stored separately. These are individual apertures only. Neither input is unconditional, and adding an input edge would turn off the corresponding condition rather than enforce it. In particular this is not the unconditional last-edge certificate now sought.

Run `python verify.py` to check the rotations, rank, exact conditional modes, and individual edge apertures using only the standard library.
