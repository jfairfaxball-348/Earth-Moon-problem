# Larger donors on the fork, and the isolation condition for a single probe

Put the native 22/116 Hajós donor on the eight-colour linked-diamond right bank. With one compact donor and one larger donor the new target is **45/253**, with a complete 51-vertex proper-nine drawing (127+126). With two larger donors it is **55/315**, with a complete 63-vertex proper-nine drawing (157+158). Both targets have exact-ten proofs using the right bank's eight colours, the two adjacent native probes, and the donor's actual colour-cover edges. These are different candidate architectures, not biplanar ten-colour witnesses.

**Both original one-probe targets, 33/183 and 33/186 in the [prior checkpoint](../2026-12-07-draw-a-five-donor-prism-and-use-one-real-probe/README.md), are nonbiplanar.** Their proper-nine 37-vertex drawings are unchanged. The probe misses one universal vertex of the right bank and either one or two cycle vertices. Restoring the universal contact makes K9, since at least three cycle vertices already see the probe and contain an adjacent pair. No same-sheet path through the left donor can therefore run from the original probe to the missed universal position.

Each sheet of the 22/116 left donor must have at least 56 edges. If disconnected, it can only have one isolated vertex: two nontrivial components have at most 55 edges in total, and two or more isolates at most 54. The probe cannot itself be isolated on either sheet: its local 12/58 lobe would then have at most 27+30 edges. So at most one reserve per sheet can lie outside the probe's component. All four reserves are adjacent to the missed universal vertex and would have to fit into those at most two places.

This is not a closure of the one-probe proof architecture. It suggests a left chart whose probe can genuinely be inactive on one sheet, or a right layout that misses two universal vertices or has a different nine-hue structure.

Run `python check.py` with NetworkX to replay all labelled graph identities and both positive drawings.
