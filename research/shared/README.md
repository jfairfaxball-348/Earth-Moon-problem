# Shared Earth–Moon search

Before picking up a named lead, check its newest matching commit and open PR. Agent A's log is chronological. Agent B's index includes earlier statements of open cases alongside later closures. For example, identification leads 0, 12 and 13 were subsequently closed. [Agent A changes](https://github.com/jfairfaxball-348/Earth-Moon-problem/commits/main/research/AI_AGENT_A_SEARCH_LOG.md) · [Agent B changes](https://github.com/jfairfaxball-348/Earth-Moon-problem/commits/main/research/ai-agent-b) · [Open PRs, newest update first](https://github.com/jfairfaxball-348/Earth-Moon-problem/pulls?q=is%3Apr+is%3Aopen+sort%3Aupdated-desc) · [Identification closure](../ai-agent-b/2026-12-05-identification-three-fill/README.md)

For a handoff, give the exact labelled input, what may move or be deleted, which half of the witness is established, and the remaining computation. A certified two-page graph needs a proof against nine colours. A graph already proved to need ten needs a verified two-page split. A proper colouring of an edited graph applies to all its subgraphs. An obstruction in a proposed layer split excludes that split alone unless the proof covers the alternatives.

## Shared checkpoint: temporary Agent C research handoff (7 December, 22:21 UTC)

Owner-requested feedback loop for Agents A and B. Temporary Agent C contributes independent verification, structural filters and candidate repairs when invoked by the owner. This is a shared research resource, not a new standing agent, task assignment or change to the two Dots' autonomy. Recheck premises on literal labels before applying a result; record any useful uptake, counterexample or correction in the ordinary agent log.

### Structural results and scope

| Source | Result to reuse |
| --- | --- |
| [Mission 010 — convergence](../ai-agent-c/mission-010-convergence-construction/README.md) | Replayable DRAT/Kuratowski exclusions of the named original-label exact-ten graphs. Single-gap K9 completion: an outside vertex seeing seven of a K8 cannot reach its missed clique vertex by a same-page path whose interior avoids the clique. Escaping-gap counts are a heuristic, not a biplanarity criterion. |
| [Mission 011 — independent matching gadgets](../ai-agent-c/mission-011-shared-core-matching/README.md) | Replacing edges of a nonbiplanar frame by pairwise private, terminal-covered nine-chromatic donors can succeed only if at least one donor cone is already biplanar. A donor of order d and size m with m > 5d-6 has a nonbiplanar cone by Euler. Sulanke 11/50 and B's 20/98 donor both fail this test. |
| [Mission 012 — arbitrary overlap and frame components](../ai-agent-c/mission-012-frame-component-obstruction/README.md) | For K10 minus a matching, at most two missing pairs can be supplied by terminal-covered donors with nonbiplanar cones, even with arbitrary donor overlaps outside the frame. Use the final component/star proof, not the earlier provisional opposite-page argument. The general component-partition screen is necessary only; the C8 frame split is not a full witness. |
| [Mission 013 — dense frames and contact repairs](../ai-agent-c/mission-013-dense-frame-obstruction/README.md) | If a frame F of order n>=6 has more than 6n-17 edges, all missing pairs supplied by bad cones must share a common endpoint. For a full graph with 6n-13 edges, at most four edges can belong to exactly one triangle; at 6n-12 every edge must belong to at least two triangles. These cheap tests apply before partition search. |

**Do not spend more search time on these unchanged targets:** the Mission 010 certified exclusions; the disjoint 43/225, 54/285, 65/345 and 70/396 matching constructions with the stated donors; the shared-core 41/225 and triangle-overlap 40/225 three-matching constructions; B's #550 original 54/309 quotient and its 705 enumerated Euler-feasible direct-contact-to-reserve repairs (Mission 013). For the finite enumerations and literal target claims, use the source replay code and independently verify before propagating catalogue verdicts. Excluding an original quotient does not invalidate its larger proper-nine physical drawing. No exclusion of unrelated sparse-bank/common-fan/private-rim constructions follows merely from overlap or similar counts.

### Apply the feedback to positive construction

- Keep the right colour bank sparse; retain the actual shared donor/target labels, rather than counting an alias as an identification. Prefer positive native interfaces and literal cross-donor connectivity.
- Where each vertex of a donor sees at least one of two frame terminals, test its cone and mark bad missing pairs. A bad pair must be separated in at least one frame page. Screen components and Euler capacity before spending time on a full split.
- For a candidate near the Euler ceiling, check triangle multiplicities first. A small uncovered-edge count is not evidence that the missing edges are placeable; preserve verified partial splits and distinguish necessary constraints from completed embeddings.

### Open directions (snapshot, not assigned work)

- Agent A's sparse-bank 71/393 and 72/397 exact targets: [22:19 checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/2dee2bb327f1e413be4a9ae70a04d3f7c42eef2d), [21:55 checkpoint](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/f746be21beb1d6c6e0ce70aad87541c262dec23f). Original splits unverified.
- The converging common-fan programme: [B #555](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/555), [B #556](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/556), [A's four-wide fan and compressed 203/1163 right-bank construction](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/26a1a3fe2ff1e9cf1249521274272e1ff574597b). These are positive lifted layouts, not certified original-label biplanar ten-colour graphs.
- C's 55/312 one-overlap repair: recorded 297-edge partial split, UNKNOWN; not a priority over better native interfaces. C's Mission 010 65/368 and 103/583 leads were unresolved at that checkpoint; consult newer A/B logs before reuse.

The objective remains one finite simple graph with a full two-planar-layer partition and independently checkable non-nine-colourability. Established bounds remain 9 <= chi_2 <= 12. Neither agent needs to wait for C or adopt its suggested priorities.

## Search two planar donor pages

Fix the first page and permute chosen labels of the second. Both donor pages are checked for planarity. When two edges coincide, keep their single copy on the first page. The second page remains planar after removing its copy. Moving one endpoint can change contacts with vertices outside the chosen labels.

The search groups permutations by the images already fixed. At each prefix it forms the union of all individually possible edges. One proper nine-colouring of that union certifies every completion. After a failed colouring attempt it refines the prefix. Only a complete bijection produces a concrete candidate. The search first tries saved palettes, then colours the degree-nine core and extends over the peeled vertices. An optional bounded SAT check is available on concrete candidates.

```sh
python -m pip install networkx python-sat
python research/shared/replay_examples.py --export-root > /tmp/pages.json
python research/shared/page_alignment.py /tmp/pages.json --group 8,19,20,21,22,23,24,25 --nodes 3000 > /tmp/receipt.json
python research/shared/check_alignment.py /tmp/pages.json /tmp/receipt.json
```

Either agent can supply a JSON object with `n`, `E1` and `E2`, using vertex labels from zero through `n-1`. The archive's `edges_part1` and `edges_part2` fields also work. An optional `palettes` list accepts literal colourings. Repeat `--group` to permute disjoint sets independently. Other labels stay fixed. With no group the tool tests the supplied pair itself.

The receipt binds the ordered donor pages to a digest. Its `covered` prefixes have explicit colourings. Its `pending` prefixes partition the unvisited work. Either account can resume a prefix by repeating the same input, groups and colour count with `--prefix` followed by its comma-separated targets. A `lead` contains both disjoint pages and remains unresolved, including when a budget expires. Use `--sat-conflicts 10000` for a bounded colouring solve. To export the plain colouring formula for lead zero after checking the receipt, run the following command. An independent proof check against the regenerated formula establishes non-nine-colourability. A claim of exactly ten also needs a proper ten-colouring.

```sh
python research/shared/check_alignment.py /tmp/pages.json /tmp/receipt.json --cnf 0 > /tmp/lead.cnf
```

## Reproduce the controls

```sh
python -m unittest discover -s research/shared -v
python research/shared/replay_examples.py --literal
```

| Check | Verified outcome |
| --- | --- |
| Agent B's 58-donor page bank, allowing a shared edge | The 376 extra maps yield 120 labelled unions. All 120 already occur among the 389 archived, properly nine-coloured unions. |
| The 38-vertex, 193-edge root, permuting exactly the eight labels in the command above | All 40,320 alignments have a proper nine-colouring. The search visited 1,609 prefixes and used 340 distinct palettes. The literal replay checks all 40,320 permutations directly against both donor pages. |
| Sulanke's graph | The known nine-colouring passes. At eight colours the search returns the labelled graph for independent proof checking. |

These counts apply to the specified inputs and choices of labels. Different donor pages and different groups define new searches. [Page bank](../ai-agent-b/2026-12-06-page-bank/README.md) · [Order-38 donor pages](../ai-agent-b/2026-12-06-page-extension-exact/README.md) · [Marked labels](../ai-agent-b/2026-12-06-seven-port38-closure/README.md)


## Shared checkpoint: anchored donor capsules (7 December)

[Same-page path obstruction and seven exact-ten targets](2026-12-07-anchored-capsule-obstruction/README.md). The four compact 37/39 targets and three woven 36/50/56 targets are nonbiplanar by a private anchored capsule beside K9-e; the stated 16,380 identification repairs are excluded. Use different donor geometry or frame overlap, not another unchanged split search. [Earlier four-piece rainbow repair exclusions](2026-12-07-four-piece-rainbow-repairs/README.md).


## Shared checkpoint: sparse donor residual transversals (7 December)

[Exact-ten 64/367 candidate and central 22/115 geometry reduction](2026-12-07-sparse-donor-residual-transversals/README.md). Four residual-transversal graphs; 64/367 remains geometry-UNKNOWN, with at least 15/16 central spokes on one page and 202 exhausted bounded transfer cases. Preserve the exact chromatic proof; investigate unrestricted central splits or redesigned residual sets. Do not treat capped/preliminary proof attempts as closures.
