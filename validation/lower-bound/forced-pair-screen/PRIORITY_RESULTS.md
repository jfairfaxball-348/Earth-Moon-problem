# Agent A log priority sweep

Source snapshot: d9b3482abc59159c69fd128cf76b1629fc58aa75. The graph input set is the Agent A search log’s labelled JSON/base64/base85 packets plus the plain switch-target inputs. Established decisions and identifiable planarity-cut records are not treated as open targets. This is the priority pass, not the repository-wide tally.

Of 1,038 distinct labelled candidate or control graphs, **184** received independently replayable nonbiplanarity certificates: **143** forced exterior returns, **40** direct Euler violations and **1** literal K9. The other 854 received no certificate. These numbers count labelled graphs, not isomorphism types or necessarily unpublished results. Four separate proofs are attached to the original standalone controls in controls/. The ten previously closed assemblies were not counted.

    python verify_sweep.py agent-a-priority-proofs.jsonl.gz.b64

Every proof row carries its labelled edge set, source blob and record pointers. The verifier checks all certificate hypotheses on those edges. At discovery we used the bound of 384 target supports and 12 Euler cut attempts per graph. The replay itself is not budgeted and does not search for a split.
