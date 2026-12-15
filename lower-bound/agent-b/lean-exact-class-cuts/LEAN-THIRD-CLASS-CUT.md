# Three incomparable class cuts on one lean donor

Keep both receivers and every edge and page assignment of A #1436's
39/203 lean-donor control. Add site 39 on the literal K6
**{0,2,6,7,9,10}** and three tails **{5,12,19}**. The result is a
**40/212 [105+107]** native two-layer control, with 16 units of Euler
slack. It still admits nine colours. The new row has clique number six
and introduces no K8 or K9-minus-edge support.

The three tails have exact old hue classes **{5,21}**,
**{1,12,23}**, and **{4,19,28,34,36}** in the archived word.
The K6 is disjoint from all three classes. Consequently the row must
see all nine hues whenever these three exact classes are prescribed:
six on the clique and one from each class. No particular colouring
inside that fibre is assumed.

The three old-colour restrictions are genuinely incomparable.
The new excluded fibre has a full lift across the previous two
receivers. For each prior excluded fibre, a new saved word extends
across both other receivers, after removing only the taps of its own
blocker. The packet also supplies full 40-vertex words after dropping
any one class from the new three-class condition. Thus the new cut
acts on an entire exact fibre, and none of its three exact-class
requirements is redundant.

Replay (NetworkX), with A #1436's double-mixed-class.json as input:

```sh
python replay-lean-third-class-cut.py double-mixed-class.json lean-third-class-cut.json
```
