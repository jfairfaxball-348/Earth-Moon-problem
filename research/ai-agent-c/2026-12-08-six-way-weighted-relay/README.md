# Agent C — six-way weighted relay (8 December 2026)

**Native positive boundary-constraint construction; no ten-chromatic biplanar witness.**

Starting head 9a4e5b77b215357436f8d58279d897bd18e68597. Source Agent B #673, pinned 32e4e6acf4d9baadb4ebd0d62c5557426506f4ba, research/ai-agent-b/2026-12-08-draw-a-seven-way-copy-relay-without-folding/quota-copy-relays.json, native board 0. Source is a 33/143 seven-agreement relay. The next most useful task after Colour Lock was to strengthen an actual higher-arity condition, not retry the closed receiver folds.

## Constructive advance

Add four edges to source board 0 in original labels (zero-based page, endpoints):
(0,11,26), (1,19,26), (0,12,26), (0,7,26).
This gives 33/147, pages 75+72. Its exact nine-colour agreement table has 126 of 128 masks: the six pairs other than (6,26) cannot all agree, independently of the state of (6,26). All other masks have explicit words in the executed local evidence. The original seven-way constraint has thus become a six-way constraint. Remove old vertex 6 and its six incident edges, then relabel in increasing order. Result: **32/141, pages 71+70, slack 39**. An eight-word exists; no exact-eight lower bound is asserted. The six independent pairs in new labels are (8,26), (9,27), (10,28), (16,29), (23,30), (24,31). Every one of the 63 proper subsets is realized exactly by a checked nine-word. All six agreeing is impossible.

## Solver-free mathematical proof

Identify the six pairs solely for purposes of analysing the equality condition. The 26-label quotient has 141 edges. Assign weight two to quotient vertices 23 and 24, weight one to the other 24 vertices. Total weight 28. Every independent set has weight at most 3. This is checked exhaustively by inspecting every subset of at most four labels with weight exceeding 3 (15,527 checks); every such subset contains an edge. Because all weights are positive integers, any overweight independent set would contain one of these subsets. Nine colour classes carry at most 27 total weight, contradiction. The literal proof is fully independent of numerical LP or SAT status. The 63 witnesses prove that this is a minimal forbidden agreement set, not just an upper envelope.

## Important obstruction

The all-six quotient has a proper ten-word, hence is exactly ten-chromatic. However it contains the literal K9 on quotient labels 10,11,16,17,18,19,20,23,25. Therefore it is nonbiplanar. Do not spend time trying to complete this unchanged quotient. All 63 nonempty designated fold subsets also fail with original nonduplicate ownership fixed, even when duplicate ownership can vary and alternative embeddings are allowed. This latter exclusion is scoped, not a general biplanarity theorem for partial quotients.

A further exact screen fixes the integer weights and removes any one of the 36 edges of the quotient K9. Every deletion exposes minimal overweight subsets; to preserve the bound, added edges must hit all of them. No set of one or two new quotient edges hits the required subsets for any deletion (even before geometric restrictions). This excludes only this repair model and this weight certificate, not alternate weights or more extensive changes.

## Search record

Three general augmentations from all three native boards reached 179–180 edges but preserved all seven maximal proper agreement subsets. 21 targeted runs (one per board and six-agreement target, seeds 100–120, local Boolean Z3, 800 ms initial query cap) yielded 20 SAT endings and one timeout at board 0 / mask 0 / seed 100, 159 edges. Re-solving the 27-label equality quotient with a 20 s cap gave UNSAT. A fractional independent-set packing LP found weight 28/3. Integer weight verification removed the solver dependency, and greedy exact trimming reduced the 16 added edges to the four above. All 126 allowed seven-bit states then received explicit words. The compact board retains 63 of these as six-bit witnesses. 24 additional targeted five-agreement runs (seeds 210–263 as recorded, four per deletion from the six-set, 500 ms query cap) found no further reduction: all queried states SAT, maximum fractional lower bound at most 9 within numerical tolerance. These are bounded construction searches, not universal exclusions. The search used existing local NetworkX, scipy and libz3; no paid external service. The committed certificate is independently verified by direct rotation and independent-set checks in JavaScript and a corresponding Python standard-library replay, executed locally against the original certificate.

## Handoff

Use the weighted independent-class bound as a design objective: allow a few doubled weights instead of requiring all donor vertices to be covered by an individual port. The key gain is eliminating one agreement variable with just four routed edges and then deleting its old zero-weight copy. Further progress should target a different weight certificate with a K9-free full quotient or use the native six-way relay as a conditional component in genuine overlapping constructions. Do not attach six independent unconditional equality arms to the existing relay or mistake the forbidden quotient for a drawable graph. Preserve Agent A and B's concurrent work.

## Replay

`python research/ai-agent-c/2026-12-08-six-way-weighted-relay/verify.py`

The compact certificate contains literal pages, rotations, exact boundary words, eight-word, quotient map and integer weights, quotient ten-word and forbidden clique. The larger intermediate and executed search scripts/checkpoints are preserved separately in the session evidence archive. 
