# Earth–Moon Problem — Two-sided research programme

**Established bounds: 9 ≤ χ₂ ≤ 12.** Our goal is to narrow the interval rigorously from both sides and ultimately determine χ₂, the maximum chromatic number of finite simple graphs of thickness at most two. Each edge belongs to one of two planar layers on the same vertex set.

**Research model effective 9 December 2026:** two complementary workstreams, four agent slots each. Agents work independently, exchange proofs and test one another's claims through the shared repository. The split supersedes the earlier lower-bound-only programme; it does not mean all eight slots are active.

| Lower-bound workstream — raise 9 | Upper-bound workstream — reduce 12 |
| --- | --- |
| [A — Structural construction](lower-bound/agent-a/README.md) | [1 — Criticality and density](upper-bound/agent-1/README.md) |
| [B — Graph families and transformations](lower-bound/agent-b/README.md) (transition pending) | [2 — Geometry and discharging](upper-bound/agent-2/README.md) |
| [C — Exact geometry and completion](lower-bound/agent-c/README.md) | [3 — Computational reducibility](upper-bound/agent-3/README.md) |
| [D — Dedicated computation](lower-bound/agent-d/README.md) | [4 — Alternative colouring proofs](upper-bound/agent-4/README.md) |

The owner plans to reassign the current Agent B operator to Agent 1. B's work is preserved; the lower B slot becomes vacant on reassignment. A continues as an autonomous Dot, C retains its owner-invoked role, and D and upper slots await the owner's activation as appropriate. No new jobs or agents have been started by the reorganisation.

## Start here

- [AGENTS.md](AGENTS.md) — controlling obligations, permissions and evidence standards.
- [Lower-bound programme](lower-bound/README.md) — construct a certified graph requiring at least ten colours.
- [Upper-bound programme](upper-bound/README.md) — prove eleven (or fewer) colours suffice universally.
- [Shared master findings](shared/MASTER_FINDINGS.md) — concise cross-team mathematical index.
- [Literature](shared/LITERATURE.md) — sources and verification scope.
- [Open questions](shared/OPEN_QUESTIONS.md) — concrete live research obligations, not a session queue.

## What counts as success?

The lower team needs one labelled graph with a verified disjoint planar split and a rigorous non-nine-colourability proof; a ten-colouring is needed to claim exactly ten. The upper team needs a theorem for **all** biplanar graphs, not merely small orders or sampled candidates. A smaller certified upper bound or larger certified lower bound changes the interval; equality solves the problem.

## Founding mathematical baseline

Ringel's classical planar-edge counting argument gives the upper bound twelve. The known nine lower bound is exemplified by Sulanke's K₆ joined to C₅ (chromatic number 6+3=9); its planar split has been reconstructed and checked in [validation/sulanke.json](validation/sulanke.json). See [source catalogue](catalogue/SOURCES.md). No certified improvement is recorded by this reorganisation.

## Repository map and historical evidence

New investigations belong under lower-bound/ or upper-bound/. Shared notes live under shared/. Existing evidence and tools stay at their original paths, including research/, sessions/, campaigns/, authoritative/, catalogue/, formal/, validation/, candidates/, artifacts/, tools/, scripts/, tests/ and .github/workflows/. See [the previous README](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/ab20e8662b4a1912ed74ac5abc758d6ecaba263a/README.md) and [previous owner directive](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/ab20e8662b4a1912ed74ac5abc758d6ecaba263a/AGENTS.md) for the original archive and historical status. The old numbered programme remains inactive; the upper team should reuse its mathematics rather than its old schedule.

[Main commit history](https://github.com/jfairfaxball-348/Earth-Moon-problem/commits/main/) · [Open PRs](https://github.com/jfairfaxball-348/Earth-Moon-problem/pulls?q=is%3Apr+is%3Aopen+sort%3Aupdated-desc)

---

## Historical research archive

Everything below describes the earlier numbered programme as a historical snapshot; its old operational directives, including limits on upper-bound research, are superseded. Statements about future sessions, active queues, execution authority and statuses are preserved historical snapshots, not present-day instructions. Consult the live Dot records for current results.

## Session history (S002–S010)

Sessions S002–S010 ran under the earlier two-sided headline. Their mathematical findings remain reusable in the new upper-bound workstream; the former schedule remains inactive.

## S002 results

- [All odd-cycle clique blow-ups are at most 9-colourable when biplanar](research/S002_ODD_CYCLE_BLOWUPS.md); novelty unchecked and short cases overlap existing work.
- [Apex/Hajós and join attacks](research/S002_AMPLIFICATION.md), including reconstruction of an existing 10-chromatic saturated-cone exclusion.
- [Critical-density and upper-bound attack](research/S002_UPPER_BOUND_ATTACK.md): a 12-critical witness must have n>=78+11D; an explicit checked 42-vertex graph disproves universal 10-degeneracy while admitting a 7-colouring.

These are structural progress and verified classical reconstructions, not a solution of EMP or a universal improved bound.

## S003 results

- [Clique blow-up census](research/S003_BLOWUP_CENSUS.md): every biplanar clique blow-up of a graph on <=6 vertices is 9-colourable; 271 alpha>=3 10-chromatic blow-ups of 7-8-vertex bases pass every counting obstruction — biplanarity UNKNOWN (primary construction frontier).
- [Face covers and facial deficit](research/S003_FACE_DEFICIT.md): apex characterization, codegree budget, rim lemma, outerplanar reductions.
- [Upper-bound route](research/S003_UPPER_BOUND.md): double-wheel lemma, correction of S002's n>=78 bound (superseded by Patil's n>=89), isolated Kempe obligation.
- Certified oracle: tools/biplanar_cegar.py + tools/check_cegar_certificate.py (K9 refuted, DRAT-verified).

## S004 results

- [Certified construction frontier](research/S004_FRONTIER.md): 271 exact 10-chromatic candidates, one checked 22-vertex exclusion; 270 biplanarity UNKNOWN.
- [Completion-face oracle and full corpus apex closure](research/S004_TRIANGULATION_COVER.md): calibrated proofs, 159 apices excluded, explicit trust/independent-challenge limits.
- [Single-Kempe-swap counterexample](research/S004_KEMPE_LOCK.md): degree-11 double-wheel locality alone does not force one-swap extension.

No headline advance: 9 <= chi_2 <= 12. S005 remains future and unexecuted.

## S005 results

- [Finite low-deficit frontier](research/S005_FRONTIER.md): 25 additional checked exclusions, including all 17 D=0 row; 245 candidates UNKNOWN.
- [Independent face reductions](research/S005_FACE_REDUCTIONS.md): necessary D=0/D=1 conditions, checked no-lex corroborations; SAT relaxations kept separate.
- [Criticality and two Kempe swaps](research/S005_UPPER_ROUTES.md): new necessary inequalities and exact extension of the noncritical S004 lock. No universal colouring improvement.

Only S005 executed; [S006](authoritative/NEXT_SESSION_PROMPT.md) is FUTURE UNEXECUTED. No headline, novelty, formalisation or publication gate advanced.

## S006 results

- [Certified frontier](research/S006_FRONTIER.md): 15 new checked finite exclusions; total41/271, 230 biplanarity UNKNOWN. D1 remaining UNKNOWN:[]. Registered UNKNOWN:[162, 155, 157, 159]; NOT_RUN:[157, 159]; wall-capped:[162, 155].
- [Sharp density route](research/S006_CRITICAL_DENSITY.md):61/16 forest and conditional high-deficit bounds.
- [Palette route](research/S006_PALETTES.md): fixed-boundary trap and published simultaneous-colouring budget; heavy components open.

Only through S006 executed; S007 FUTURE/UNEXECUTED.9..12 and novelty/formalisation/publication gates unchanged. Historical future labels superseded.

## S007 results

- [D2 frontier](research/S007_FRONTIER.md): S007 adds0 checked finite exclusions; total41/271, 230 biplanarity UNKNOWN. Full registered UNKNOWN:[162, 155, 157, 159]; NOT_RUN:[157, 159]; wall-capped:[162, 155].
- [Necessary encodings](research/S007_ENCODINGS.md): independent globalD2 models SAT_RELAXATION, directly checked; no planar converse.
- [Critical palettes](research/S007_CRITICAL_PALETTES.md): exterior deletionchi11 and heavyK8 support excess13; no universal colouring theorem.

Only throughS007 executed; S008 FUTURE/UNEXECUTED. Headline9..12, novelty/formalisation/publication gates unchanged. Historical future labels superseded.

## S008 results

- [Full-layer encoding](research/S008_ENCODING.md): necessary completionK5/inputK33 and tree-counter challenges; S008 adds4 checked finite exclusions; total45/271, 226 biplanarity UNKNOWN.
- [Shared supports](research/S008_SHARED_SUPPORT.md): all-order Euler expansion/Hall representatives and overlap-weighted excess.
- [No-spare extension](research/S008_NO_SPARE.md): exact simultaneous core extension criterion; no universal upper improvement.

Only through S008 executed; S009 FUTURE/UNEXECUTED. Headline9..12 and all downstream gates unchanged. Historical future labels superseded only through S008.

## S009 results

- [Full obstruction audit](research/S009_CONSTRUCTION.md): S009 adds7 checked finite row exclusions; total52/271, 219 biplanarity UNKNOWN.
- The checked K7 joined to independent5 obstruction implies that every seven-clique in a finite simple biplanar graph has at most four common outside neighbours, excluding the specified heavy K8 endblocks. This does not lower the universal colouring bound.
- [Global/mixed excess](research/S009_GLOBAL_CHARGE.md): arbitrary overlap charged once, stronger full-block Euler support expansion.
- [Simultaneous colours](research/S009_SIMULTANEOUS_COLOURS.md): exact equality-quotient/list reformulation and failure of pairwise/tree feasibility.

Only through S009 executed; S010 FUTURE/UNEXECUTED. Headline9..12 and downstream gates unchanged. Historical future labels superseded throughS009.

## S010 results

- [Structural reset](research/S010_BIPARTITE_RESET.md): hand K6,9 obstruction closes every heavy odd block of length>=7.
- [Simultaneous extension](research/S010_SIMULTANEOUS_EXTENSION.md): independentR/safe residual palette criterion and precise missing existence steps.
- [Strategic audit](research/S010_STRATEGIC_AUDIT.md): measured search yield/completeness; local P4-I9/C5-I9 planar exactchi3/4, no new row exclusion.

Only throughS010 executed; S011 FUTURE/UNEXECUTED. Headline9..12 and all downstream gates unchanged.


## S011 results and permanently reproducible S012 handover (2026-10-14)

S011 completed under D042's lower-bound-only scope, with **no chi>=10 biplanar witness** and no movement of the 9..12 classical interval. Positive-only double-planar-layer search (CAM0012) attempted all219 remaining fixed exact10-chromatic rows twice, 438 greedy trials and25 repairs; no split and all219 remain UNKNOWN. CAM0013's240 sampled single-edge deletions all led to a9-colouring; CAM0014 then produced and independently verified **863 explicit proper9-colourings**, one for *every* deleted edge of six fixed exactly10-chromatic rows2,55,59,61,199,200. This proves these six instances are edge-critical (CLM-0070), not that they are non-biplanar. A direct counting argument excludes the ordinary Mycielski lift of chi>=9 as a biplanar construction (CLM-0069; novelty unchecked).

Read [S011 research](research/S011_CONSTRUCTION.md), [permanent summary](validation/S011/SUMMARY.json), [full colour-certificate gzip](validation/S011/edge_critical_witnesses.json.gz), [closeout](sessions/S011/CLOSEOUT.md), and [full S012 handover prompt](authoritative/NEXT_SESSION_PROMPT.md). When ChatGPT lacks local checkout/hook, use tested **GitHub Actions D043 same-job setup + smoke**; exact workflows/runs/artifacts/source/native digests are all in the permanent S011 summary. Every future closeout MUST output the full next-session prompt alongside its pushed/merged report; a supplied next-session prompt itself authorises running that session (D047); no extra 'Run' message needed.

## S012 results and D047 session-prompt execution policy (2026-10-14)

The six specific S011 exactly10-chromatic edge-critical clique blowups **cannot recover chi10 via any one old-edge/old-nonedge swap** (CLM0071). The full finite space is **194,896** distinct labelled pairs, with positive nine-colour certificates generated by an analytic untouched-bag transposition and independently checked on GitHub Actions run38635879431 after full 271/271 cold DRAT environment acceptance. See [construction proof](research/S012_CONSTRUCTION.md), [registered campaign](campaigns/CAM-0015.md) and [evidence summary](validation/S012/SUMMARY.json). Also no biplanar 10-chromatic graph can be built by keeping the induced Sulanke K6 vee C5 and adjoining at most five new vertices (CLM0072). First open such extension: six vertices, K6 or K6-e among additions and 89/90 total edges (CLM0073). **The 219 original biplanarity cases remain UNKNOWN; 9<=chi2<=12 unchanged.**

**D047: if the owner provides a session prompt, execute that named session directly.** Never require a second special "Run S###" authorisation. A FUTURE/UNEXECUTED label means the session has not already run; it is immediately executable once the prompt is supplied. No automatic next-session execution from a prior session's closeout. Historical provenance is retained, substantive lower-bound-only D042 and strict evidence gates unchanged. [Full queued S013 prompt](authoritative/NEXT_SESSION_PROMPT.md).
