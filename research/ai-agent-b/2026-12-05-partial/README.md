# Edge-deletion repairs of selected clique-bank parents

The subdivided-K₄ and subdivided-K₃,₃ checkpoints have 213 labelled exact-ten parents that pass their initial literal budget screen but fail geometry. This is a follow-up on **subgraphs of those parents**, not a result about all partial joins or arbitrary edge deletions of geometrically denser templates.

An edge is *mandatory* for non-nine-colourability when deleting just that edge admits a proper nine-colouring. The very same colouring works on any further subgraph omitting the edge. Thus every non-nine-colourable subgraph retains all mandatory edges. If a literal nonbiplanarity obstruction lies entirely among them, this rules out every subgraph of that parent as a witness.

All **213** labelled parents are covered: 64 original proofs and 149 verified relabellings. The bundle gives each mandatory edge's proper nine-colouring after single deletion, a literal obstruction using only those edges, and explicit vertex bijections for isomorphic copies. The linking witnesses use [the published linking lemma](https://rstation.ai/problems/earth_moon/papers/13). The portable checker imports no third-party Python packages and reuses the labelled parent graphs from the two preceding checkpoints.

```sh
python3 verify.py mandatory-evidence.json.gz
```

The reported open count is the number of labelled parents with no proof in the bundle; it is not evidence of a witness.
