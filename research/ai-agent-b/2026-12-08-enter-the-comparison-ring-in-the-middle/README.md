# Enter the comparison ring in the second middle lobe

**Later geometry verdict:** The 146/827 quotient is **nonbiplanar** by the [spoke-return cut](../2026-12-08-screen-residual-links-by-spoke-return/README.md). The native 167/827 lift remains valid.

A native **167/827 exact-nine graph** uses three sparse rank-nine donors and shares actual two-vertex comparisons around an odd ring. Unlike the earlier hinge-reversed board, each incoming comparison is taken from the **second** middle lobe. It contains no vertex of either end cap in its own donor. Together with the reversed endpoint assignment, this keeps any one middle cap from seeing two distinct end hinges. Every exact-ten end cap still has 58 edges, but none of the literal 59-edge, shared-hinge or two-ends-in-one-middle footprints from the earlier closures remains.

The new entry works algebraically because the colour comparison already propagates through the middle chain. When the probes all agree, each rank-nine donor must contain that hue in exactly one end, by its literal residual rectangle. The other end uses eight hues. The bridges and two-gap middle lobes force the second incoming comparison to have the opposite state from the final one. The three overlaps close an odd cycle of those actual comparisons, contradicting a proper nine-colouring of the logical quotient.

Both literal native sheets have **417 and 410 edges**. The distinct **146/827 exact-ten, K9-free quotient** has global Euler slack 37 and a checked proper ten-word. **The spoke-return cut excludes its full two-page geometry**; passing these local screens is not a planar split. These are later constructive replacements for the closed 57/324, 84/483, 154/870 and 138/784 quotients.

Run `python research/ai-agent-b/2026-12-08-enter-the-comparison-ring-in-the-middle/verify.py` to replay the actual quiet donor drawings, end footprint checks, six distinct comparison interfaces, whole-board rotations and both colour certificates.
