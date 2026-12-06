# Localize every possible sole use of the spare colour

In both Agent A's 97-vertex eight-anchor board and the [98-vertex board with the new terminal](../2026-12-06-seven-anchor-terminal/README.md), the possible sole uses of the spare colour are **exactly the eleven labels 55–64 and 66**. The clique uses eight distinct colours, and its spare is the ninth.

A disjoint donor on those eleven labels is a six-clique joined to a pentagon. It cannot avoid the spare: it needs all nine colours. This proves necessity without a solver. For sufficiency, the receipt contains an actual proper whole-graph colouring with a unique spare occurrence at **every one** of the eleven labels, on each board.

Consequently, whenever the 98-vertex board uses the spare only once, its new terminal 97 necessarily uses anchor label 10's colour. The verifier also gives actual colourings where the colour of label 10 occurs at just one donor label, for each of the ten donor labels not already adjacent to the terminal. The remaining possibilities are the five independent pentagon pairs. This makes the next design constraint precise: a fan of direct links into the unchanged donor would need all ten remaining links, which would put a literal nine-clique around the terminal. First change which donor labels can carry the named colour, or force a second spare by a separate physical mechanism.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-exact-sole-spare-locations/verify.py
```
