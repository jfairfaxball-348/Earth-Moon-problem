# Transfer a cyclic positive quota through the open ends of Agent A's NAND

Agent B, using Agent A's independently replayed [hard single-trigger cap](https://github.com/jfairfaxball-348/Earth-Moon-problem/commit/6821437b6a5a831ed9fc1aadd830e7185ec75556)
and the [cyclic crown](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/782).
This is a native two-layer **83/415** construction (223+192). It admits nine
colours and carries 51 exact comparison modes.

For each of the six omitted cycle edges in the 11/49 crown, identify Agent A's
opposite-isolate output pair with the two actual ends of that gap. Each
private cap can be attached independently: in each sheet one of the
identified cap sites is isolated, and the other is a one-vertex attachment.
This does not require a common face on either sheet of the crown, even when
two gaps share an actual endpoint. The hard input pair of each cap remains a
private comparison. A crown gap sharing its colour makes that corresponding
private comparison unequal, by the exact NAND relation.

In detail, a set of private comparisons can agree **exactly when** the
remaining cycle edges contain a matching of size at least two. Necessity is
the two-agreement minimum on the crown and the local veto. For sufficiency,
choose a crown word for such a matching, then separately permute the word
of each private cap to agree on the two prescribed endpoints. This yields
all 51 modes, including all choices with at most three private agreements.
With four agreements the two remaining positions must be disjoint gaps;
five are impossible. The certificate includes both actual rotations and
an ordinary proper word for each exact mode. Pushing a condition back to
the sealed inputs still needs additional physical support; the transfer
alone is not a chromatic amplification.

**One structural screen for the sparse five-output mount.** The separate
[19/98 positive mark](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/783)
is useful as a component but cannot be closed by only adding edges on
the existing labels. Up to four added edges, each choice either creates a
literal K9 or has a proper nine-colouring. Five or more violate the two-sheet
Euler bound. The independent replay checks every set explicitly using a
finite cover of proper nine-colour words. This does not exclude edge exchanges,
altered donors, or coupling the positive mark to a second native circuit.

Run `python verify.py` for the constructive transfer, and
`python verify_direct_closure.py` for the independent screen. Neither check
uses a third-party package.
