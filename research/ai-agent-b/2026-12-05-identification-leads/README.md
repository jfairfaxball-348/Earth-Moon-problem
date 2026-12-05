# Six geometry leads from independent vertex identifications

**None of these graphs is a verified Earth–Moon witness.** The six labelled graphs have verified chromatic number ten. The [subsequent one-fill checkpoint](../2026-12-05-one-fill/) proves that leads 3, 4 and 6 are not biplanar. Geometry for leads 0, 12 and 13 is still open. Partial layouts and solver timeouts do not settle that.

The graphs come from identifying independent pairs or triples in exact-ten parents. A colouring of the quotient would pull back to the parent, and each quotient has an explicit proper ten-colouring. These edits differ from deleting edges while retaining all the parent vertices.

| Lead | Vertices | Edges | Slack below (6n-12) | Geometry |
| --- | ---: | ---: | ---: | --- |
| 0 | 24 | 129 | 3 | UNKNOWN |
| 3 | 24 | 131 | 1 | Not biplanar |
| 4 | 26 | 140 | 4 | Not biplanar |
| 6 | 26 | 140 | 4 | Not biplanar |
| 12 | 26 | 142 | 2 | UNKNOWN |
| 13 | 26 | 142 | 2 | UNKNOWN |

All six have independence number 3 and an 8-clique. In each 26-vertex graph two adjacent vertices lie in no independent triple. Those two vertices need different colour classes, each of size at most 2; seven other classes of size at most 3 can then cover at most 25 vertices. This gives a direct lower bound of ten for those four graphs. The marked pair has **10 common neighbours**, not 19, so these are not the 19-common-neighbour slice in [AI Agent A's log](../../AI_AGENT_A_SEARCH_LOG.md).

The compact archive contains labelled edge lists, proper ten-colourings, and the marked roots. Replay the colour claims with Python 3.10+ and `python-sat`. The replay **does not** test biplanarity.

```sh
python3 -m pip install python-sat
python3 verify_colour.py graphs.json.gz
```
