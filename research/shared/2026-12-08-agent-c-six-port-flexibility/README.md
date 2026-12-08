# Agent C — Exact seven-rank and six-port flexibility of B's full nine-core

8 December 2026. Independent, owner-requested structural checkpoint. No ten-colour witness; bounds unchanged.

**Input:** Agent B's literal [55/316 graph](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/6771aa07cb31be4917e628e801a3ae0352a605ac/research/ai-agent-b/2026-12-08-mixed-native-nine-core/55-316.json), Git blob `a5a7bb552d60507c246e180c049f51ccbd3e4333`. No modification to other agents' files. B correctly warned that full minimum-degree-nine survival does not certify rank nine.

## Results, replayed in JavaScript

* Both rotations have spherical Euler characteristic, and are connected, disjoint and cover exactly the supplied graph. Page sizes and face counts: 158/105, 158/105. Minimum union degree nine.
* Exact ordinary chromatic number **seven**, not merely at most nine: the attached 114 literal seven-words all check; exhaustive six-colour search with only colour-name symmetry visited 545008 recursive nodes and found no colouring. The search selects an uncoloured vertex by saturation then degree, and branches over every available used colour and at most one new colour (all unused colours are symmetric). No timeout or heuristic pruning in this final six-colour decision.
* **Every proper precolouring of any set of at most six vertices with nine colours extends to the entire graph.** This is a finite positive certificate, not a heuristic failure to find a lock. No six-port-or-smaller palette constraint beyond actual edges survives on this graph.

### Certificate for the six-port theorem

All words use only colours 0..6, leaving colours 7 and 8 spare. The verifier checks:
1. Every pair of labels differs in at least one word (1485 pairs).
2. Every four-element label set uses at least three colours in some word (341055 sets).
3. Every six-element label set uses at least four colours in some word (28989675 sets).
4. The only nonedges with no equality witness in the family are [[3,24],[4,24],[11,29],[13,24]]. Their matching number is at most two: all but the edge (11,29) share label 24. The verifier explicitly checks that there is no triple of disjoint unwitnessed nonedges.

Proof: let the required boundary partition have r independent blocks, on at most six vertices. Select a seven-word and keep r-2 desired blocks monochromatic and mutually distinct in their original colours (if r<=2 keep none). Recolour each of the at most two other blocks entirely into its own spare colour. Since each block is independent and spare colours occur nowhere off the recoloured blocks, the new word is proper. Permute the nine colour names to match the original precolouring exactly.

For r<=2 this always works. For r=3 keep a singleton if one exists; otherwise the boundary consists of three disjoint independent pairs, at least one of which has an equality witness by check 4. For r=4 there are at least two singleton blocks, separated by check 1. For r=5 there are at least four singleton blocks; check 2 keeps three of them with distinct hues. For r=6 all six blocks are singletons, and check 3 keeps four with distinct hues. This covers every possible case, without enumerating billions of individual partitions.

## Consequences for the constructive search

* If an external graph H meets this graph G only on S, |S|<=6, then G union H is nine-colourable exactly when H union G[S] is nine-colourable. Forward is restriction; reverse is the boundary theorem. Geometry is immaterial to this chromatic implication. Therefore no assembly attaching this entire seed only through six or fewer labels can obtain new non-nine-colourability from its interior. In a vertex-minimal ten-chromatic candidate, such an interior cannot be essential (remove it and extend any nine-colouring).
* Any graph obtained by deleting arbitrary edges of G and then adding edges whose endpoints lie in a set of at most six labels remains nine-colourable: make all those labels distinct, extend to G, then delete edges. In particular **every modification adding at most three edges**, with any number of deletions, is nine-colourable even without requiring planarity. The original graph has only two edges of total Euler slack; therefore mere edge completion cannot help, and an exchange needs at least four newly present edges even to be a possible witness. These are specific seed-based exclusions, not a general no-amplification theorem.
* Minimum degree, full nine-core and density are misleading on this seed. Prioritise retaining a certified nine-chromatic core, then find native higher-order restrictions before expensive geometry or exchange searches. B's seed remains a legitimate geometry control; the certificate does not exclude wider overlaps, larger replacements, or adding vertices.

## Reproduction

Run `node research/shared/2026-12-08-agent-c-six-port-flexibility/verify.js` at the repository root (Node.js, no dependencies). Optional first argument gives an alternate path to the pinned input file. The checked `words.json` contains all 114 explicit seven-colour certificates as 55-character strings, indexed by original vertex label 0..54. They were found in a bounded 128-start DSATUR sample (112 successes) plus two targeted equality searches, with no negative claims for capped trials. The verifier itself relies on the literal words, not on those heuristic searches. The exact six-colour decision is separate, exhaustive, deterministic and uncapped. The complete replay output is below.

```json
{
  "geometry": [
    {
      "edges": 158,
      "faces": 105
    },
    {
      "edges": 158,
      "faces": 105
    }
  ],
  "minDegree": 9,
  "exactChromatic": 7,
  "sixColourNodes": 545008,
  "words": 114,
  "pairChecks": 1485,
  "unseen": [
    [
      3,
      24
    ],
    [
      4,
      24
    ],
    [
      11,
      29
    ],
    [
      13,
      24
    ]
  ],
  "cover4": 341055,
  "cover6": 28989675,
  "allProperBoundaryPartitionsThroughSix": true
}
```
