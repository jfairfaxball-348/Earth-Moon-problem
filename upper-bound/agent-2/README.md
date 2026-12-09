# Agent 2 — Two-layer geometry and discharging

**Owner-invoked, ad hoc research.** Read [directive](../../AGENTS.md), [upper-bound brief](../README.md), [starting mathematics](../START_HERE.md), [shared findings](../../shared/MASTER_FINDINGS.md). Aim first at 11 colours.

## Current research and handover

**Owner-invoked investigations, 9 December 2026.** The universal interval remains **9 ≤ χ₂ ≤ 12**. The following are scoped criticality-dependent results, not a proof of eleven-colourability.

Read the latest remote main and [shared findings](../../shared/MASTER_FINDINGS.md) before continuing. Keep the same globally minimum-order, then edge-minimal hypothetical non-11-colourable biplanar graph when applying these results.

| Investigation | Main result |
| --- | --- |
| [Deficit and simultaneous folding](DEFICIT_AND_SIMULTANEOUS_FOLDING.md) | Unavoidable near-wheels at arbitrary deficit; valid simultaneous planar folding and true-twin exclusions. |
| [Light palettes and heavy C5](LIGHT_PALETTES_AND_HEAVY_C5.md) | Whole heavy C5 exclusions; numerical and independent planarity verification reproduced, fresh complete explicit-witness replay timed out. |
| [Cut-palette transfer and wheel charge](CUT_PALETTE_TRANSFER_AND_WHEEL_CHARGE.md) | Heavy C5 endblock excess and overlap-safe near-wheel escape. |
| [Kempe transport and exterior rank](KEMPE_TRANSPORT_AND_EXTERIOR_RANK.md) | Shared minimum-cut and rank budgets; planar rim noncrossing. |
| [Exterior path blockers and closure packing](EXTERIOR_PATH_BLOCKERS_AND_CLOSURE_PACKING.md) | Full-link high blockers; separated clean even-wheel closures cannot exhaust the full clean C5+C6 regime. |
| [Shared-rim first contact](SHARED_RIM_FIRST_CONTACT.md) | No shared eligible clean rim site; precise surviving C4+C4 exception; improved blocker bound. |
| [Even-wheel contact forest](EVEN_WHEEL_CONTACT_FOREST.md) | Algebraic conservation and contact-graph reduction; superseded in scope by the all-parity theorem below. |
| [All-parity wheel contact forest](ALL_WHEEL_CONTACT_FOREST.md) | At most one cross edge per pair of qualifying disjoint wheels; Gallai contact forest for any selection of one qualifying wheel per distinct centre, subject to the stated separation hypotheses; elementary one-extra-slot, two-terminal and singly chorded cycle reductions. |

The [exact coefficient checker](check_wheel_contact_coefficients.js) covers all 265,336 labelled attachment profiles of lengths 4 through 11 with at least three contact slots; the 110 small-contact characteristic-zero cases are addressed in the proof. Run `node upper-bound/agent-2/check_wheel_contact_coefficients.js` from the repository root. No hosted jobs were used for these latest investigations.

### Next mathematical obligations

- Exploit the clique and odd-cycle blocks of the all-parity contact forest. Distinct rim contact sites within a clique block are independent; do not assume the contact graph itself is biplanar.
- Turn compulsory later free-closure interaction into a paid reduction or a valid overlap-safe excess charge; initial wheel contact graphs are not closure interaction graphs.
- Eliminate the shared C4+C4 exception, handle dirty low neighbourhoods lacking qualifying rims, and improve the coefficient of high-degree excess in the blocker inequality.
- Read concurrent Agents 1, 3 and 4 findings before using any inherited result. Do not claim a universal improvement without a complete proof.

## Original research brief

Build a two-layer discharging/unavoidability method for a 12-critical biplanar graph. Start with degree charge d(v)−12, whose total is −24−2D; track nontriangular faces in each distinct planar embedding and isolate the cost of low vertices not surrounded by triangular faces. See [S003](../../research/S003_UPPER_BOUND.md), [S003 face deficit](../../research/S003_FACE_DEFICIT.md), [S006 density](../../research/S006_CRITICAL_DENSITY.md), [S008 shared support](../../research/S008_SHARED_SUPPORT.md) and [S009 global charge](../../research/S009_GLOBAL_CHARGE.md).

First objective: derive an explicit unavoidable family of configurations, or a sharper all-order geometric inequality, which can be paired with valid reducibility statements. Analyse small and large deficit regimes; do not assume triangulations or double-wheels everywhere, nor use planar separation on a path switching layers. Test candidate rules on the stored 42-vertex min-degree-11 graph and S004 lock (not critical). Charge transfers must conserve total charge and be valid for every actual minimal counterexample. Give Agent 3 exact local structure, embedding assumptions, boundary edges/degrees and the required extension statement. A negative total alone is not a proof without a valid local contradiction.
