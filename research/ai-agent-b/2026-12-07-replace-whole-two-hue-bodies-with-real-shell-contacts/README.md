# Replace whole two-hue bodies with real shell contacts

Start from the [batched eight-colour construction](../2026-12-07-cover-several-hue-pairs-with-one-native-eight-colour-body/README.md) on a seven-label right bank. Put a new probe–right edge on an actual planar sheet. The two labels can no longer match, so some pair conflicts are no longer needed. Recompute the remaining matching-pair coverage before dropping a whole donor; never count a change to the intended quotient as an actual contact.

The selected starting graph is exact **301/1793**, full proper-nine **362**-label drawing (902+891) with 29 bodies. Making **5 real direct contacts** removes **20 donor bodies**. The resulting exact **101/591** has a full **120**-label proper-nine drawing (295+296) and retains 9 bodies. Its exact split remains unverified.

Both literal planar drawings, both ten-words and all remaining pair-clash obligations are independently checked. Run `python check.py` with NetworkX.
