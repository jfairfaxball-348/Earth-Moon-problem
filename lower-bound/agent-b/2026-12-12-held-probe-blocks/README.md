# Two drawable meanings of a held-edge veto

These augmentations of the [actual interlocked comparison](../2026-12-12-interlocking-banks/) and its [single-star follow-up](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/1058) leave the held edge $xy$ on an actual planar layer. Each fresh probe sees both held endpoints. The new graph on the probes is an actual edge or an actual path, not a colour quotient.

## Why the held-equal control survives

If $x=y$ in an old nine-colouring with the edge withheld, a probe with eight old contacts sees at most seven colours, leaving at least two choices. A probe with seven old contacts retains at least three. Hence every old equal-end word extends over either probe block. In fact any forest of new probes with at most eight old contacts per probe, including both ends, extends each equal-end word by colouring from a root.

More generally, if a probe graph $T$ is mounted so site $v$ sees at most $9-d_T(v)$ old labels including both ends, the equal-end condition leaves at least $d_T(v)+1$ choices at each site, which always suffices by greedy colouring. With the edge present, minimum lists of size $d_T(v)$ can fail on blocks such as an edge, a clique or an odd cycle. It is the actual list obstruction, rather than the number of attached contacts, that matters.

## Two checked vetoes

* **Same-hue edge.** Two eight-support probes are adjacent. When both old supports see eight distinct colours and miss the same hue, their singleton lists clash. Native examples include 35/179, 44/223 and 51/249.
* **Different-hue path.** On an actual path the old-support sizes are 8, 7, 8. The leaves can be forced to different hues $a,b$, while the centre has the two-list $\{a,b\}$. This old word cannot extend. In each receipt that very colouring **did** extend to the preceding two-probe board: one centre spoke has been traded to make room for the third probe. Examples at 36/187, 45/231 and 52/257 are independently replayed.

## A native block preserving both vetoes

In two 52/258 receipts we restore the traded spoke by reassigning probe edges between pages, without moving any edges of the old base. Thus the actual original adjacent pair is still a subgraph and keeps its same-hue veto; the extra real leaf eliminates a second old word that **did** extend to the original pair. All three probes then have eight actual old neighbours. They still form a forest, so every held-equal word is safe. This combines two checked veto types in one drawing rather than relying on separately drawable parts. The two excluded words are supplied independently, along with a surviving full nine-word.

In each case, the full new graph still has a checked proper nine-colouring. An equal-end word is supplied for the graph with only the reserved edge withheld. Both planar layers of the full augmented graph are checked. The proof establishes two concrete ways to remove different parts of the nine-colouring space while preserving the same geometric closing-edge strategy; it does not establish that their accumulated vetoes cover all nine-words.

Run \`python -S verify.py\` for the complete rotations, old incidences and lost, retained and equal-end words.
