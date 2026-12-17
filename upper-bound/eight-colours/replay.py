"""Replay the finite checks, leaving the recorded files untouched."""
import difflib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CHECKS = (
    "attainment", "palettes", "independent", "sparse", "disjoint",
    "eight", "pairs", "audit_pairs",
)


def main():
    for check in CHECKS:
        expected = (HERE / (check + ".txt")).read_text(encoding="utf8")
        actual = subprocess.check_output(
            [sys.executable, "-B", "-S", check + ".py"], cwd=HERE,
            text=True, encoding="utf8")
        if actual != expected:
            delta = difflib.unified_diff(
                expected.splitlines(keepends=True), actual.splitlines(keepends=True),
                fromfile=check + ".txt", tofile="replay")
            raise SystemExit("".join(delta))
        print("PASS", check, flush=True)


if __name__ == "__main__":
    main()
