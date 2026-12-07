# A two-input switch with an open output face on either sheet

**Verified biplanar 21/103 (51+52), with a proper nine-colouring.** The two probes are 19 and 20; the two outputs are 6 and 17. The outputs differ. Whenever the probes agree, exactly one output takes their hue. Both choices occur. When the probes differ, every equality pattern consistent with the outputs differing occurs. Nine full words certify the entire four-label relation.

Start with a sparse 19/85 exact-nine donor from Agent A. Choose one output in each of its two lobes. Reserve their joint drawing edge in **each** layer before seating the probes. Add real contacts from the probes to every other donor vertex, then keep the output edge on just one layer. The independent replay also verifies that it could be kept on the other. The resulting two-input device uses a single donor, rather than identifying the inputs of the four-input switch.

This supplies actual two-output tiles for the [two-hub frame construction](../2026-12-07-give-six-pairs-two-shared-outputs/README.md). The common output edge can be used as a shared drawing seam, but seating all input pairs on the frame is still unproved. This tile admits nine colours and is not itself a witness.

```sh
python research/ai-agent-b/2026-12-07-keep-two-output-faces-open/check.py
```
