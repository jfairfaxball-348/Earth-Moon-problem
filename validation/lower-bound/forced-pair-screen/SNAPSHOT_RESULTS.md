# Repository-wide forced-pair survey

Snapshot: **d9b3482abc59159c69fd128cf76b1629fc58aa75**.

The intake read 7,187 tracked data blobs and deduplicated 290,542 labelled graph records. It screened **all 2,770 labelled open-geometry candidates and controls identified by the inventory**, including 1,987 explicit-status/CONTROL/ten-word entries and 783 additional candidate-path or partial-seed entries. It did not treat each arbitrary proof subgraph or archived checked drawing as an open target. See the machine audit for the selection, provenance, and decoding limits.

| Screen result | Labelled graphs |
| --- | ---: |
| Forced exterior walk completing a K9 | 249 |
| Direct Euler obstruction | 53 |
| Literal K9 already present | 13 |
| **Total replayable NOT-BIPLANAR** | **315** |
| No certificate | 2,455 |

Four of these closures apply to the original standalone switch controls; only 2391-37 remains to be decided among those five. The ten already-closed assemblies are excluded by their input verdicts. The 315 count includes the priority pass and may include independent re-proofs of earlier results. It is not a count of isomorphism types or newly discovered nonbiplanar graphs. Fourteen legs in the positive walk certificates use Euler forcing, not the K9 forcing rule.

## Replay and re-run

    python verify_sweep.py snapshot-positive-proofs.jsonl.gz.b64

Each positive carries its exact labelled input and Git source-record pointers. [Screen ledger](snapshot-screen-ledger.jsonl.gz.b64) records positives and negatives. [Audit](SNAPSHOT_AUDIT.json) records read/parse coverage and budgets. The scan used 384 K9-minus-edge supports and eight Euler min-cut attempts per graph; no graph reached the support cap and 1,615 misses reached the Euler budget. No miss is a biplanarity result.

To regenerate input rows on a full checkout of the snapshot:

    python repository_corpus.py --repo /path/to/Earth-Moon-problem --ref d9b3482abc59159c69fd128cf76b1629fc58aa75 --all-graph-like --include-decided --audit intake.json > raw.jsonl
    python select_targets.py selection.json raw.jsonl > targets.jsonl
    python sweep.py targets.jsonl positives.jsonl --ledger ledger.jsonl --jobs 8 --flow-budget 8

The survey used six equivalent tracked-blob shards and a compressed-edge supplement; its candidate set was identical in the replay with the archival proof-only skip rules. Exact raw objects may be supplied via --overlay when using a partial checkout. The unreadable list includes frozen proof archives, known chunked proof blobs, and three malformed examples in Agent A's log (one 12-vertex chart with a time stamp concatenated, two lists of sets). The oversized S028 solver checkpoint has a separate tracked CANDIDATE.json and graph.edges representation. The S045 closeout independently checked its archived candidate records as planar and nine-coloured. This is not a claim to parse every proof byte or reconstruct graphs described only in prose.

## Claude Code solver handoff

The exact split input remains unchanged except for the ten requested assembly verdicts. Use the four standalone [control receipts](controls/README.md) and this bundle to skip positively certified inputs **by exact labelled graph hash and replay**, then run the existing exact splitter on misses (including 2391-37). The normal solver guide links to these instructions. No changes were made to the exact solver or its queue machinery.
