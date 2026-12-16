"""Keep one copy of each ten-colour proof instead of one per attempt.

Retries used to copy the verified non9.drat into every new attempt directory. This
compares each copy with the one in the previous attempt, byte for byte, and replaces
an identical copy with a hard link to it. Every path still opens the same proof, so
`earth_moon_solver.py verify` works as before. Safe to rerun.

  .venv\\Scripts\\python.exe artifacts/tmp/earth-moon-queue/share-proofs.py [--dry-run] [QUEUE]
"""

import argparse
import filecmp
import os
from pathlib import Path

NAME = "non9.drat"


def share(queue, dry_run=False):
    totals = {"shared": 0, "bytes": 0, "already": 0, "different": 0, "busy": 0}
    for home in sorted((queue / "attempts").iterdir()):
        proofs = [p / NAME for p in sorted(home.iterdir()) if (p / NAME).is_file()]
        for old, new in zip(proofs, proofs[1:]):
            size = new.stat().st_size
            if os.path.samefile(old, new):
                totals["already"] += 1
                continue
            try:
                if old.stat().st_size != size or not filecmp.cmp(old, new, shallow=False):
                    totals["different"] += 1
                    continue
                if not dry_run:
                    link = new.with_name(NAME + ".link")
                    link.unlink(missing_ok=True)
                    os.link(old, link)
                    try:
                        os.replace(link, new)
                    except OSError:
                        link.unlink()
                        raise
            except OSError as exc:  # a running search has it open: leave it for next time
                totals["busy"] += 1
                print(f"left {new}: {exc}", flush=True)
                continue
            totals["shared"] += 1
            totals["bytes"] += size
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("queue", nargs="?", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    done = share(args.queue, args.dry_run)
    print(f"{'would share' if args.dry_run else 'shared'} {done['shared']} copies, "
          f"{done['bytes'] / 1e9:.2f} GB; already shared {done['already']}, "
          f"different {done['different']}, busy {done['busy']}")
