# Turn the real output bridge into a selector

**Verified biplanar 41/205, with a proper nine-colouring.** When the four inputs share one hue, exactly one of the two adjacent outputs must take it. Both output choices have full nine-colour witnesses. This is a conditional selector, not a claim to require ten colours.

Start from the [literal 42/207 clause](../2026-12-07-real-four-port-colour-clause/README.md). In each nine-chromatic donor delete one edge incident to its output. Choose both deletions from the sheet already carrying the output bridge. Use the exposed seats to identify the other endpoints into one real hinge. Keep the original bridge. The two altered donors are now joined by the Hajós construction: in any eight-colouring each deleted edge would have equal endpoints, so the common hinge would force equal hues across a retained bridge. This is impossible.

If all four inputs take the same hue in a nine-colouring, the reassembled donor still needs that hue. The probe contacts leave only the two outputs available to carry it, and their bridge permits exactly one. The replay checks the original donor lower bounds, each edge deletion and labelled identification, both planar layers and both full colour words. The same local construction produced 21 native hinge choices in this source; the checkpoint retains one fully checked example. The goal is to use this as a two-output relay while preserving actual room for the common hinge and both output faces.

**A smaller three-input form.** Use the [39/204 three-input drawing](../2026-12-07-bridge-the-shared-gate-face/README.md). Its two modules already share gate 17. Deleting just the two output-to-gate-17 edges instantiates the same two Hajós deletions without any further vertex identification. This gives **39/202 (101+101)**. Under an equal input hue it again admits both choices of exactly one output. The replay checks the live overlap, both actual layers and both full colour words.

```sh
python research/ai-agent-b/2026-12-07-make-the-bridge-select-a-reserve/check.py
```
