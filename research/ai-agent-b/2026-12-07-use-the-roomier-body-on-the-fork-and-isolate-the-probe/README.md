# Larger donors on the fork, and the isolation condition for a single probe

Put the native 22/116 Hajós donor on the eight-colour linked-diamond right bank. With one compact donor and one larger donor the new target is **45/253**, with a complete 51-vertex proper-nine drawing (127+126). With two larger donors it is **55/315**, with a complete 63-vertex proper-nine drawing (157+158). Both targets have exact-ten proofs using the right bank's eight colours, the two adjacent native probes, and the donor's actual colour-cover edges. These are different candidate architectures, not biplanar ten-colour witnesses.

**The original 33/183 one-probe target from the [prior checkpoint](../2026-12-07-draw-a-five-donor-prism-and-use-one-real-probe/README.md) is nonbiplanar.** Its valid 37-vertex lift and proper nine-colouring are unchanged. The right bank plus probe is the compact 12/59 chart: restoring its missing anchor contact gives K9, and restoring its missing cycle contact gives the [excluded 12/60 core](../2026-12-06-compact-saturated-core/README.md). Consequently, no same-sheet path through the left donor can run from the original probe to either missed right position.

Each sheet of the 22/116 left donor must have at least 56 edges. If disconnected, it can only have one isolated vertex: two nontrivial components have at most 55 edges in total, and two or more isolates at most 54. The probe itself cannot be isolated on either sheet, because the local 12/58 lobe containing it would then have at most 27+30 edges. So only one vertex per sheet can lie outside the probe's component. All four reserves need to receive a right fan edge without using that component. Two available vertices across the sheets do not suffice.

This closes only the named **33/183** left-and-right sizing, not the distinct 33/186 target or the proof architecture. It suggests designing a roomier left chart with a genuinely inactive probe on one sheet, or replacing the compact right-plus-probe chart by one without the same path restriction.

Run `python check.py` with NetworkX to replay all labelled graph identities and both positive drawings.
