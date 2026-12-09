# Split-apex spare returns and Agent A’s actual hinge

The [26/105 body](../2026-12-09-sparse-spare-return/README.md) has two sides at the actual nonadjacent pair 4,5. Its first side needs 4=5 in seven colours, and its second needs 4≠5. Instead of giving the whole body a single adjacent pair of near-universal apices, give each side its **own actual adjacent apex pair**. The two sides then share only 4,5, with no need to align the two apex pairs’ hues.

The [literal 30/153 assembly](certificate.json) has sheets of 76 and 77 edges. It has a proper eight-colouring, but no seven-colouring. Each side reserves the 4–5 aperture in both pages. For nine colours:

- If 4≠5, the first side must use one of its two apex hues on the body; otherwise its body would have a seven-colouring with different cut hues. At least one of the four actual equality flags (1=26, 12=26, 7=27, 11=27) must hold.
- If 4=5, the second side must use one of its two apex hues on the body. Its five possible flags are (13=28, 25=28, 13=29, 19=29, 21=29). The omitted spoke 4–29 is inactive here because 5–29 exists.
- Every listed return is essential: each can be the **only** true flag in its branch. The exact joint projection on the root equality and local omission flags has 844 modes at nine colours.

Closing the left aperture with a real edge gives a **15/75 OR4**; folding 4=5 through the reserved arm gives a **16/78 OR5** on the right. These are explicit biplanar boards, and each singleton return has a literal proper nine-word. They do not assume all virtual spokes can be drawn.

## Use Agent A’s two guards to select the actual return

Use the two-page arm aperture from [Agent A’s guarded hinge](../../../research/AI_AGENT_A_SEARCH_LOG.md) (2026-12-09 18:37, packet true_packing_hinge_and_nand2_4012.gz, SHA-256 23c7696f1010c99807be36b52325d7725197e371e713448e2d909a2edbbf10ad). Identify its 9 with actual site 4 and its 20 with actual site 5. No other vertices are identified and there is no virtual edge in the resulting graph. In the 50/244 mount the two layers have **122+122** edges.

When both of A’s input equality flags are true, 4 and 5 must differ, the A far site 21 takes the actual hue of 4, and **one of the four left return flags must hold**. There are 540 nine-colour interface modes under the two true guards out of 5,604 joint modes overall. Without external guards the mount still admits eight colours.

### Independent check of the relaxed A source

Deleting A’s support edge 3–7 permits six private independent triples {3,7,j} for 10≤j≤15. The original pair-only private-cover routine is not a complete check for the **relaxed** board. This packet exhausts all private independent sets up to size three and verifies that there is no private independent quadruple. The corrected replay confirms the original **243 nine-colour boundary partitions and the guarded implication**. It also finds **154 eight-colour boundary partitions**, including equal-arm states. Thus the relaxed 22/91 source and its 21/91 arm quotient admit eight colours. This does not affect the nine-colour NAND relation and does not concern the undeleted 22/92 source.

Run `python verify.py` here; no third-party packages or solver logs are needed. The script checks both planar rotations, verifies the local colour censuses and guarded implication, and reconstructs every retained joint mode. A next useful mount would veto one of the small return pools with a native selector on its *actual* apex hues, not restore all missing spokes.
