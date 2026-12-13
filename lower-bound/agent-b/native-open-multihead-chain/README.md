# Native multihead selector chains, with every single comparison open

Use copies of the four-way selector, each with its own probe and two clique names reserved as chain anchors. Identify the right anchor of a copy with the left anchor of the next, and join the consecutive probes by a real edge. No probes are identified. The recorded 27+30 local split isolates a chosen anchor on the smaller page. On that page every bridge joins different components, because the anchor on one side was isolated; on the other page the pieces are vertex sums along the path.

For t copies this gives **11t+1 vertices, 58t−1 edges and 2t+2 exposed comparisons**. Restore all exposed comparisons. Every lobe would then force its probe to match at least one of its one or two incident shared anchors, by the ten-chromatic K7+C5. Each actual bridge prevents both of its probes from matching their shared anchor. There are t lobes and t−1 bridges, so this is impossible in nine. An explicit ten-word is provided for each restored graph. In the native unmodified graph every exposed arm is demonstrated as the unique true external branch: point the other lobes' anchor matches inward toward the selected arm's lobe.

Every single comparison has a complete native restoration. Re-embed its lobe using its original comparison-restoration chart, then choose the isolated anchor in every other lobe toward the restored lobe. Every bridge still has an isolated anchor on at least one side, so all the illustrated branches are real. The portable replay checks 3- and 5-head examples: 34/173 with eight arms, and 56/289 with twelve.

The comparisons have **several distinct heads**. Shared exterior routing between different heads cannot be contracted as a single star, which is the limitation in the earlier cap-forest obstruction. The local Euler debit, before any duplicated attachment edges, is 4t+5. These are positive selector modules, not a complete ten-colour graph. Wider native capacity or actual interior overlap is still needed to consume their arms.

Run \`python -S replay.py\`. The JSON wraps the actual labelled inputs and rotations in gzip/base64 to keep the branch small.
