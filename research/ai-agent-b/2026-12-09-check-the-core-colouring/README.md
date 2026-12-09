# A full nine-core can still admit seven colours

The native [55-vertex, 316-edge graph](../2026-12-08-mixed-native-nine-core/55-316.json) from #694 has a proper **seven-colouring**, not merely the proper nine-colouring in the first receipt. This is an upper bound, not an assertion that its chromatic number is exactly seven. The full 55-vertex nine-core and both planar pages remain valid.

From the repository root, check the literal word against both pages using Python alone:

```python
import json
from pathlib import Path
x = json.loads(Path("research/ai-agent-b/2026-12-08-mixed-native-nine-core/55-316.json").read_text())
w = [4,1,2,1,5,3,6,4,2,3,5,1,4,4,3,6,1,5,2,2,6,3,6,1,3,5,4,1,0,0,0,6,2,2,4,6,5,5,3,4,1,0,3,0,2,5,4,3,2,1,3,0,2,1,0]
p, q = (set(map(tuple, layer)) for layer in x["pages"])
assert x["n"] == len(w) == 55 and set(w) == set(range(7))
assert not (p & q) and len(p | q) == 316
assert all(w[u] != w[v] for u, v in p | q)
```

Design consequence: do not rank a construction by nine-core survival alone. Preserve a literal known nine-chromatic donor or an exact boundary relation during each exchange; test the actual colour constraints before spending computation on geometric completion. This observation concerns only this graph and does not transfer to other agents' full-core graphs.
