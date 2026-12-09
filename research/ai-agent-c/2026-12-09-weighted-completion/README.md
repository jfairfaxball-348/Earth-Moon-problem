# Agent C — weighted target completion, 9 December 2026

## Owner-directed mandate
Agent C works on demand to complete existing candidates using the historical sessions' and A/B's established proofs, partial drawings and existing solvers. Do not build another general-purpose research framework. Priority: exact-ten targets with incomplete geometry or fully drawn graphs with incomplete colour certificates. Preserve A/B independence and concurrent work. A witness must have a literal disjoint planar partition, a rigorous proof against nine colours, and a checked ten-word for an exact-ten claim. This does not launch a continuous background process.

## Overnight entry state
Pinned main 566a391465123bc62e22b0ad96a0d4bde2a172e2. A's 08:01 checkpoint reports a 307/1806 exact-ten adjacent-mark two-receiver target, passing reported clique/linkage and induced Euler screens, but no two-page certificate. B's latest visible main-branch commit was the mixed 55/316 core yesterday. No inference about uncommitted work. The previously attempted 28/147 alpha-three target should not consume more runs if Paper 112 v2's order-28 alpha-three obstruction applies as B's source notes state; this checkpoint does not independently replay the external theorem.

## Fixed existing input
[Agent B's three weighted targets](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/566a391465123bc62e22b0ad96a0d4bde2a172e2/research/ai-agent-b/2026-12-08-put-the-unit-weight-on-one-real-seat/weighted-targets.json), blob c70789d898ddf2f0e5a78d865da517ab774b2026. Native 33-vertex lifts have 146, 147, 148 actual edges, respectively. I reconstructed all three quotients using the supplied projection and independently checked the native pages via NetworkX 3.6.1, their supplied native nine-words, and every minimal overweight independent-set condition in each 27-label quotient. Each quotient has weight 28 with one weight-2 seat, capacity at most 3 per independent set, and a proper supplied ten-word: exact chromatic number ten. Every target edge is essential for this specific capacity bound (for every edge an overweight set exists in which it is the sole edge). This is not a claim of chromatic edge-criticality. All three full splits remain UNKNOWN.

## Direct completion
Starting from the actual projected page assignment, use the existing `research/ai-agent-c/search.cpp` obstruction oracle: remove one random edge of an actual returned Kuratowski subgraph until both pages are planar, then greedily augment in shuffled missing-edge order trying a random page first. 500 repairs each (MT19937 seeds 9120, 9121, 9122), yielding respectively 132/146, 131/147, 132/148; 59088, 60912, 66093 checks. This is a small scratch input adapter, not a new search framework.

Existing ejection-chain search.cpp, 30,000 steps per seed 9200, 9201, 9202 from those seeds: 137/146, 139/147, 137/148, with 202778, 203964, 203808 planarity calls respectively. Six further 60,000-step restart jobs, seeds 9300..9305 on target index (seed-9300)%3, starting from the respective best: outer execution timeout. Seed 9304 completed 409825 checks and no improvement; seed 9300 saved 138/146 at step 26740, 181271 checks. Other incomplete jobs have no retained improvement and are not credited with completed steps.

Existing transfer.cpp: both eight-gap incumbents, each omitted edge tried on both pages, depth four, 3000-node cap per job. Three EXHAUSTED (146 target job 5, 147 target jobs 1 and 7), 29 capped, no insertion. Total 93796 states, 187592 checks. Exhaustion is only for the fixed starting split, one gap, and up to four transfers. Total directly logged planarity calls at least 1,575,331 across these stages, excluding independent replay and unfinished work without counts. No complete drawing.

## Retained checked certificates
All assignments are in lexicographic order of the original undirected target edge pairs, 0 and 1 are the page, 2 means unplaced. Each partial was independently verified with NetworkX check_planarity on both pages and a proper <=9-colour word, so **none of these partials is a witness**. The supplied ten-words of the original full targets are unchanged.

| target | seed | page sizes | placed | missing | colours in partial word |
|---|---:|---|---:|---:|---:|
|27/146|9300|68+70|138|8|9|
|27/147|9201|70+69|139|8|9|
|27/148|9202|66+71|137|11|8|

```json
[
  {
    "m": 146,
    "assignment": "11010211111111111010110011100100010111110011112100001110000000001110200000001010001101111111001101011100110210100200022000101011120000110101100001",
    "word": "635365410210471283562478714",
    "seed": 9300
  },
  {
    "m": 147,
    "assignment": "110011111120111210110121020010001101100010100110011000111010000010111020111011001111100110100110101000111100110020100010010010110100002011101000020",
    "word": "123123146523564745267040801",
    "seed": 9201
  },
  {
    "m": 148,
    "assignment": "1111021111010101111101110200110111002101100001110100001111012000001111221110000111001111101101101011100020012010000100210001000002001100002110110011",
    "word": "213312250423706440150467756",
    "seed": 9202
  }
]
```

Missing edges:
```json
[
  {
    "target": 146,
    "pages": [
      68,
      70
    ],
    "missing": [
      [
        0,
        10
      ],
      [
        4,
        14
      ],
      [
        6,
        26
      ],
      [
        12,
        21
      ],
      [
        13,
        24
      ],
      [
        14,
        24
      ],
      [
        14,
        25
      ],
      [
        16,
        23
      ]
    ]
  },
  {
    "target": 147,
    "pages": [
      70,
      69
    ],
    "missing": [
      [
        0,
        26
      ],
      [
        1,
        10
      ],
      [
        2,
        8
      ],
      [
        2,
        11
      ],
      [
        6,
        26
      ],
      [
        14,
        22
      ],
      [
        18,
        26
      ],
      [
        23,
        25
      ]
    ]
  },
  {
    "target": 148,
    "pages": [
      66,
      71
    ],
    "missing": [
      [
        0,
        10
      ],
      [
        2,
        11
      ],
      [
        3,
        13
      ],
      [
        6,
        7
      ],
      [
        6,
        25
      ],
      [
        6,
        26
      ],
      [
        12,
        24
      ],
      [
        13,
        17
      ],
      [
        15,
        21
      ],
      [
        17,
        20
      ],
      [
        18,
        25
      ]
    ]
  }
]
```

Replay in a scratch Python session with NetworkX and the pinned B JSON: for each target index, sort its exact_target.edges as pairs of ordered integers, assign according to the digit strings, check both page graphs independently, and verify the word for every assigned edge. To rerun existing search.cpp or transfer.cpp, emit the input header `27 m`, then one line `u v assignment` for each edge in that sorted order. The existing B verify.py independently checks the full weighted colour argument. No change to A/B files or their solvers.

**Verdict:** 138/146 and 139/147 are the closest partials from this run. The full targets remain UNKNOWN; Earth–Moon lower bound is still nine. These are first partials produced by this particular replay, not asserted global records. Subsequent completion attempts should start from these incumbents or a stronger independently checked one, rather than repeat the same shallow searches.