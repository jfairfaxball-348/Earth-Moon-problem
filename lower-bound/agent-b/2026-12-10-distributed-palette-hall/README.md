# Compare two real edge palettes with a distributed rank-eight block

This uses [Agent A's native 13/66 real-spare rim receiver](../../../research/AI_AGENT_A_SEARCH_LOG.md) (commit e74da41911ad9110082c4199a05302935b441e33) and the new [spare-switch and four-rim controls](../2026-12-10-opposed-rim-caps/README.md). A physical edge carries the unordered pair of its endpoint colours; nothing is compared by identifying colour labels.

## A native four-terminal palette gate

Start with a private K8 and four distinct external vertices a,b,c,d. Every private vertex sees either both a,b or both c,d, and both kinds of private vertex occur. There is no exterior vertex touching the whole K8. In a nine-colouring, each private vertex has at least seven available hues. Hall's condition on a proper subset of the private clique is automatic. It fails for the full clique exactly when all eight lists are the same seven-set. In terms of the old sites this is exactly when the two displayed unordered palettes agree and consist of two distinct hues.

Native 12/44 graphs realise 2+6, 3+5 and 4+4 class sizes. Each takes eight colours and admits precisely 13 of the 15 four-terminal partitions in nine. A native 12/46 chart also owns both actual edges ab and cd on opposite sheets. It admits the five partitions with distinct endpoints and either one shared hue or none, and rejects the two labelled patterns with identical edge palettes. The checker derives all projections from the literal graphs, not from data attached to colour names.

More generally if every member of a private K_k sees exactly 10−k old vertices, its nine-hue lists have size at least k−1. Failure is exactly when every member sees the same set of 10−k distinct colours. These are real palette tests with distributed contacts, not virtual complete-edge coverage. Each K8 gate adds eight vertices and 44 edges, four fewer than its Euler increment of 48. In ten colours the private clique can always be extended greedily if distinct gates have no shared private vertices or cross edges.

## Three tests cover all nine-words of the old real-spare cap

Three K8 tests at a time cover all proper nine-colourings of Agent A's actual 13/66 graph. The literal covers in target-30, target-35 and target-36 select different terminal pairs and produce K9-free **37/198** graphs, each with an explicit proper ten-word. Their full geometry is **unverified**. A separate rank-ten 31/174 control uses three K6 tests on the sparse 13/57 cap. Because its edge count is tight and it has a four-site separator, it is **not biplanar**, independent of which planar partitions of its local pieces are used.

To recheck colouring, reduce each K8 block to two forbidden boundary partitions. Then independently test the actual old vertices with those constraints. The cap word need not be unique and the checker does not assume a repertoire of colour names. This replay verifies that the whole graph is not nine-colourable without being handed a global UNSAT answer.

## Geometric design rules for the next graft

- In a plane triangulation a separator contains an induced-subgraph cycle, as shown in the [pentagon separator note](../2026-12-10-opposed-rim-caps/README.md). Two simple cycles on at most four common vertices cannot be edge-disjoint. Thus two edge-disjoint triangulations on at least six vertices cannot produce any separator of size at most four. This rules out the tight 31/174 control and explains why a real cross-link or spare capacity is important.
- On a frozen planar layer a connected private component enters one face of the old drawing; all its old incidences must occur at that face. For a private clique on the two sheets, all its vertices occupy one common face on **at least one** sheet. Indeed each private vertex has an ordered pair of face labels and any two vertices agree in some coordinate, since they have an actual edge. If two disagree in the first coordinate they share the second, and every other vertex must share that same second coordinate. This gives a constructive face-placement filter.
- The native comparison gate is not automatically graftable into another planar drawing, and a fixed-chart miss does not exclude a remount. Consider a nonclique rank-eight body, whose private vertices need not obey the clique face rule, or use a sparser old colour authority. Real shared sites or real links between private blocks can alter their separator obligations, but must be verified on the whole graph.

Run `python verify.py` with NetworkX and PySAT (CaDiCaL backend).
