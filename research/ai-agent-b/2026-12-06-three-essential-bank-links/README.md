# All three pair-link blocks matter on a new old palette

Using [Agent A’s three-bank drawing](../../AI_AGENT_A_SEARCH_LOG.md), we routed eight additional interbank contacts in a **95-label, 556-edge** redraw. It has disjoint planar pages, a full 9-core and an explicit proper nine-colouring.

For the displayed colouring of the exterior, each bank is colourable alone and every pair is colourable together, but there is **no simultaneous colouring of all three banks**. Furthermore, dropping *any one* of the three blocks of pairwise links restores a simultaneous colouring with that same exterior. This rules out a merely pairwise explanation for the conditional failure. The displayed palette was a proper colouring of the entire original graph, not a palette that the source already excluded.

This is a literal three-way constraint, not a ten-colour lower bound. `python verify.py` checks both page splits, enumerates the three finite list domains and joins their pair relations. It also checks all three explicit counterfactual colourings.
