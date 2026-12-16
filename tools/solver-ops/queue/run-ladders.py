"""Run the subgraph ladders named on the command line, one after another, beside the rounds run."""
from pathlib import Path
import subprocess
import sys

QUEUE = Path(__file__).resolve().parent
TREE = QUEUE.parent / "intake-worktree"
PYTHON = QUEUE.parents[2] / ".venv" / "Scripts" / "python.exe"
if __name__ == "__main__":
    with (QUEUE / "ladders.log").open("a", encoding="utf-8") as log:
        for source in sys.argv[1:]:
            log.write(f"=== {source}\n")
            log.flush()
            subprocess.run([str(PYTHON), str(QUEUE / "engine/tools/earth_moon_queue.py"), "ladder", str(QUEUE),
                            source, "--drat-trim", str(QUEUE.parent / "earth-moon-offline/drat-trim.exe")],
                           stdout=log, stderr=subprocess.STDOUT, cwd=TREE,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
