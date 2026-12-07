# Put the two virtual centres on the two outer windows

The slim 69-edge sleeve in Agent A’s virtual-apex construction has the same colour rule as the original sleeve: centre 12 and each of 13 and 14 must avoid guard 11’s hue. Every frame vertex is adjacent to 12; every frame vertex other than 13 and 14 sees guard 11 directly. A proper nine-colouring would leave only seven hues for an eight-chromatic frame.

The new frames have two independent geometries. In the **serial** frame, split an edge from the first added K7, displace centre 14 to the new tail, and leave centre 13 on the original block. In the **fork**, split two independent edges of the original K8. Its central block now has clique number six; each of the two terminal K7s contains a virtual centre. In both shapes each successive Ore step maintains the eight-colour floor. Each archive includes a labelled ten-word for the exact target and a separate proper nine-word for an actual drawn lift.

| Frame | Exact-ten target | Drawn lift and pages |
|---|---|---|
| forked-central-knots | 35/191 | [40 labels (100+91)](literal-35-191-forked-central-knots.json) |
| serial-terminal-knots | 35/191 | [40 labels (99+92)](literal-35-191-serial-terminal-knots.json) |
| forked-central-knots | 42/232 | [50 labels (120+112)](literal-42-232-forked-central-knots.json) |
| serial-terminal-knots | 42/232 | [50 labels (117+115)](literal-42-232-serial-terminal-knots.json) |


These physical lifts keep all 69 sleeve edges on their original pages and project onto exactly the displayed target edges. The exact target graphs are **not** certified biplanar. Keeping the two fork openings on distinct edges gives a different routing task from running another serial terminal-window search.

    python audit.py literal-*.json
