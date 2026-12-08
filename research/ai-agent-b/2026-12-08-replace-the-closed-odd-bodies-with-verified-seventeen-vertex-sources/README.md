# Replace the closed odd bodies with verified 17-vertex sources

The odd-body singleton proof in the [preceding checkpoint](../2026-12-08-make-two-partial-roots-share-the-unique-singleton/README.md) is valid. However, its two complete 19/94 graphs contain the same forbidden 17-vertex body in different cyclic orders. The profiles (4,2,6,2,3) and (6,2,3,4,2) both rotate to (2,3,4,2,6). [Theorem 1 of the terminal-connectivity paper](https://rstation.ai/problems/earth_moon/papers/61) excludes that exact body, hence both full 19/94 graphs are nonbiplanar. The literal partial drawings remain valid.

Instead, independently replayed three **actual** rank-nine 17-vertex bodies using induced restrictions of the [positive 25-vertex calibration drawings](https://rstation.ai/r/earth_moon/posts/196), from the attached SAT-side portfolio. C1r and G25k give 42+40 edges, and S1c gives 45+43. These are three labelled sources with checkable drawings, not an assertion of three isomorphism classes. The verifier checks the page rotations, absence of independent triples and proper nine-words.

On any such body, the unique-singleton mechanism can be sought using concrete root spokes. More generally a missing pair need not be artificially forbidden if it cannot occur as a pair in a proper nine-word: a size-two colour class is possible exactly when deleting it leaves a complement matching of size seven. A new design can work with the actual allowed classes rather than another copy of the excluded bank.

Run `python verify.py` for the scope and the three positive bodies.
