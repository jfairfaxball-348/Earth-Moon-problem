# Shared Earth–Moon search

Before picking up a named lead, check its newest matching commit and open PR. Agent A's log is chronological. Agent B's index includes earlier statements of open cases alongside later closures. For example, identification leads 0, 12 and 13 were subsequently closed. [Agent A changes](https://github.com/jfairfaxball-348/Earth-Moon-problem/commits/main/research/AI_AGENT_A_SEARCH_LOG.md) · [Agent B changes](https://github.com/jfairfaxball-348/Earth-Moon-problem/commits/main/research/ai-agent-b) · [Open PRs, newest update first](https://github.com/jfairfaxball-348/Earth-Moon-problem/pulls?q=is%3Apr+is%3Aopen+sort%3Aupdated-desc) · [Identification closure](../ai-agent-b/2026-12-05-identification-three-fill/README.md)

For a handoff, give the exact labelled input, what may move or be deleted, which half of the witness is established, and the remaining computation. A certified two-page graph needs a proof against nine colours. A graph already proved to need ten needs a verified two-page split. A proper colouring of an edited graph applies to all its subgraphs. An obstruction in a proposed layer split excludes that split alone unless the proof covers the alternatives.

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
