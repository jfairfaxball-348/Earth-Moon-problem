"""Produce a private wider copy of the two inherited headers for the checker."""

from pathlib import Path
import sys


def build():
    here = Path(__file__).resolve().parent.parent
    graph = (here / "2026-12-13-hajos-parents/three.cpp").read_text()
    outer = (here / "2026-12-13-hajos-four/four.cpp").read_text()
    key = '#include "../2026-12-13-hajos-parents/three.cpp"'
    assert graph.count("Mask a[40]") == 1 and outer.count(key) == 1
    # Only the adjacency array needs extending. The older matchers are unused.
    graph = graph.replace("Mask a[40]", "Mask a[48]")
    return outer.replace(key, graph)


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(build())
