# Two disjoint native receivers and a common-word routing gate

[Agent B #1377](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1377) extends the earlier low-degree colour gate to every **connected** degree-nine exterior over two fixed bases. I checked its endblock argument and independently enumerated the maximal cliques and verified its positive packets: 407 and 412 nonedge equalities, 64 and 62 maximal cliques, and 1,865 and 1,828 clique/outside-site tests. Its structural input is the classical [degree-choosability theorem](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i3p29): the only connected obstructions have all blocks complete or odd cycles. The construction here deliberately has **two components** outside the old graph.

## Native control

Start with the pinned [35/190 fold](https://github.com/jfairfaxball-348/Earth-Moon-problem/blob/284d0a8794102bc9d5140e0432fc8e4d57ba5251/lower-bound/agent-a/2026-12-14-paired-native-folds/native-190.json). Transfer old edge 22–25 to the other page and mount two new nonadjacent degree-nine receivers. Their two old contact sets are disjoint and both lie on the original 31-site board. The resulting **37/208** has checked pages **104+104**, a proper nine-word, K8-freeness and two units of Euler slack. This is a CONTROL.

Four fixed 31-site words have extension counts as follows. Each row enumerates every possible colouring of the four earlier private sites, not selected examples.

| Old graph | Left only | Right only | Both |
|---:|---:|---:|---:|
| 3 | 0 | 6 | 0 |
| 21 | 0 | 42 | 0 |
| 23 | 46 | 0 | 0 |
| 4 | 8 | 0 | 0 |

The two physical components cut different modes. There is no common-anchor switch ring or K9-minus-edge terminal, and there are only two satellites, not a grid. The fixed-chart obstruction below is stronger than a density count for this choice of architecture.

## One proper old word extends every independent degree-nine receiver in these charts

On each page of a fixed old drawing, a new independent site lies in one face and can touch only vertices of that face boundary. This remains true when several such sites are present, by restriction to one site and the old graph. A new site with at most eight neighbours always has a hue left. A degree-nine site can fail only when its nine contacts use all nine hues. Therefore, if one proper old word leaves a repetition in every nine-subset of every union of one face boundary from each page, it extends **any number** of independent new sites of degree at most nine that are drawable in those fixed charts. Choices of hue at different new sites do not interact.

The seven explicit charts in this packet are the original rotation and six embeddings obtained by single old-edge transfers. Their face-pair unions yield 111 distinct nine-site supports. One proper full word of the old graph has a repetition on **every** support, in all seven charts. This directly certifies the gate for any independent receiver bank in those charts, not just the 6,085 distinct pairs of supports. The statement does **not** cover other rotations after the same transfers, different base graphs, edges between new sites, or degree-ten satellites.

Run `python replay-receivers.py` for both splits, the full mode counts and a fresh enumeration of all face-union supports. The next useful search must change the available geometry or the colour mechanism, not simply add more independent receivers to these same charts.
