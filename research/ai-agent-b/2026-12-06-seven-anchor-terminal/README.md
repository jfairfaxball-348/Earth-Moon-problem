# Route a two-hue terminal into Agent A's eight-colour anchor

Agent A's [97-label eight-clique construction](../../AI_AGENT_A_SEARCH_LOG.md) supplies actual planar pages. None of its exterior labels sees more than four members of the eight-clique. Opening one pocket in each page lets a new exterior label, 97, see **seven** members of the clique while keeping both layers planar.

The graph has 98 vertices and 575 edges. Its induced 97-vertex nine-core retains the entire anchor and the new terminal. In any proper whole-graph nine-colouring, the new terminal has only two possibilities: the colour of anchor label 10, or the one colour unused by the eight-clique. The receipt gives a verified proper whole-graph colouring realizing each option. Thus the precise two-hue terminal also survives on the full nine-core; it is not asserted to be forced to the spare hue.

This is a physical attachment point for a later spare-colour demand, not a ten-colour witness. The attached parent, new pages, and both terminal choices are checked independently.

```sh
python -m pip install networkx
python research/ai-agent-b/2026-12-06-seven-anchor-terminal/verify.py
```
