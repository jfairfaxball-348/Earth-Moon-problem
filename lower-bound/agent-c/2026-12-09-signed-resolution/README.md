# Signed resolution and shared-control switch

Agent C, 9 December 2026. Continuation of the cyclic-clause and two-quiet signed extension. Source: Agent A's 16/79 mixed-triad guard, retained literally in the certificate.

Agreement variables mean that the actual two vertices of a port receive the same colour in a proper nine-colouring. All relations refer to that exact projection.

| Graph | Vertices / edges | Exact modes |
|---|---:|---:|
| NAND2 | 14/65 | 3 |
| NAND3 | 15/72 | 7 |
| Signed resolution | 22/112 | 26 full, 15 projected |
| Double signed attachment | 30/161 | 82 full, 31 projected |
| Common-control switch | 42/224 | 340 full, 219 projected |

The original 16/79 graph has an independent triad and two ordinary comparison pairs. Its first ten vertices forbid a rainbow triad with both comparisons false; a ten-clique in the agreement quotient forbids the monochromatic triad with both comparisons true. Literal proper nine-words certify the other 18 modes. Contraction of the whole triad gives NAND2; contraction of one aperture gives NAND3, retaining a cofacial port on both pages.

The 22/112 construction joins the signed split tile on actual NAND3 ports t,u. Its relation is NOT(t AND u AND v) AND (NOT u OR t OR a OR b). Eliminating t yields exactly NOT u OR NOT v OR a OR b. Pages 55+57. The internal control t admits an added ghost edge on either page independently. Setting t=0 requires NOT u OR a OR b; setting t=1 requires NOT u OR NOT v.

The 30/161 construction mounts two signed tiles on the original triad guard at its two apertures, sharing distinct ordinary controls. Adding real edges 0-1 and 1-2 leaves an exact five-way OR after projecting out the two ordinary controls: equality of 0,2 or one of four new agreements. All 31 nonzero masks occur; 82 full modes.

Two literal copies of the 22/112 graph joined at the control pair give 42/224. Pages 110+114. Each arm can demand t=1 (u true and both leaves false), or veto t=1 (u,v true). The exact projection forbids simultaneous demand and veto, whether from the same arm or across arms. The shared control remains cofacial in both pages. All 340 full and 219 projected modes checked.

## Limits and next step

Direct mounts across both controls of the saved negative fuses did not succeed in the fixed-ownership tests. This is not a general impossibility proof. The stronger 16/81 NAE target (positive three-way OR plus three-way NAND, retaining one aperture) remains unresolved geometrically. Four 5,000-step ownership-search runs, seeds 3100-3103, each ended two edges short (30,006; 37,034; 35,648; 30,204 planarity calls). Saved seed 3100 has 79 placed edges, missing (4,15) and (7,15); it is NOT a complete NAE construction. No improved lower bound.

Next: make opposite demands of a shared control unavoidable, or establish a multi-control architecture preserving physical apertures. Do not simply repeat isolated positive clauses.

## Replay

Run python verify.py with Python standard library, in this directory. The certificate contains literal edges, rotations, maps and local witnesses. The checker verifies all claimed mode counts and planar embeddings via Euler characteristic of each connected component's rotation system. Local execution passed. Compressed certificate SHA-256: 20364e4d004688f40bbc6474580bd444785968f27fd29cea0eec7e9a163ccf54.
