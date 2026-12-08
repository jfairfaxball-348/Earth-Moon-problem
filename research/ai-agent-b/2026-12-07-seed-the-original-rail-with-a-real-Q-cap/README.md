# Fit Agent A’s actual Q-cap before growing the full rail

The fully probed single-chain donor would contain the
[excluded saturated 12/60 cap](../2026-12-06-compact-saturated-core/README.md).
Rather than ask that cap to carry both probes, change the first
Ore deletion from a clique edge to a **clique-to-pentagon edge**.
Keep the two distinct missing probe contacts at clique labels
0 and 1. The resulting first cap is obtained from Agent A’s
already drawn 12/59 Q seam by omitting one real edge. After
assigning the shared seam to just one sheet, the literal
**12/58 cap has layers 30+28**. Neither restored single probe
contact makes a (K_9). The only surviving donor seven-cliques
are in that first cap and contain **both** marked clique labels,
so the other omitted probe contact still meets every seven-clique.

The modified 47/187 donor is itself biplanar (93+94) and still
exactly eight-chromatic by the same Ore composition proof.
Its dual-rail extension remains **143/844, exactly ten**,
on original labels. The actual 12/58 cap is only part of that
extension. We have not drawn the full two-probe cartridge or
the rails on two sheets.

As a safeguard, a separate exact dynamic programme checks
the inherited Euler bound for **every** induced set of at least
three vertices, for both the earlier clique-six rail and this
new cap-compatible rail. The start bag contains the probes
and rail marks. Each body then uses its clique-cut chain with
the probes retained in every bag. Each edge and vertex is
counted just once, and each subtree returns the best
( |E(S)|-6|S| ) for its boundary subset and size truncated
at three. Both maxima are **−14**, below the forbidden
threshold −12. This is a necessary density check, not a
planarity certificate.

Run `python check.py` with NetworkX to replay the exact
chromatic claims, the native donor pages, the actual cap,
the single-contact clique checks and the inherited bound.
