"""Daily upkeep for this queue, run from the solver worktree: pull, refresh, pre-screen, restart, ledger.

  .venv\\Scripts\\python.exe artifacts/tmp/earth-moon-queue/daily.py [replay seconds, default 45]

Stops the rounds run only while the queue file changes, then starts it again before the slow ledger
build. Subgraph ladders posted by the agents (tracked directories named `*subgraph-ladder`) run in
the background afterwards, one at a time; the next refresh passes their results on. Commits only
validation/lower-bound/solver-verdicts and pushes without force. Stops at the first failure.
"""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from hashlib import sha256

QUEUE = Path(__file__).resolve().parent
REPO = QUEUE.parents[2]
TREE = QUEUE.parent / "intake-worktree"
PYTHON = REPO / ".venv" / "Scripts" / "python.exe"
CHECKER = QUEUE.parent / "earth-moon-offline" / "drat-trim.exe"
VERDICTS = "validation/lower-bound/solver-verdicts"
PUSH = ["git", "-c", "credential.https://github.com.helper=", "-c", "credential.https://github.com.helper=manager",
        "-c", "credential.https://github.com.username=jfairfaxball-348", "push", "origin", "HEAD:refs/heads/main"]


def call(*command, quiet=False, cwd=TREE):
    done = subprocess.run([str(c) for c in command], cwd=cwd, capture_output=True, text=True, errors="replace")
    if done.returncode:
        raise SystemExit(f"failed: {' '.join(map(str, command))}\n{done.stdout[-2000:]}\n{done.stderr[-2000:]}")
    if not quiet:
        print(done.stdout.strip()[-3000:], flush=True)
    return done.stdout


def running():
    lines = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'python*' -and $_.CommandLine -match "
                            "'launch-rounds.py|earth_moon_queue.py\"? run' } | ForEach-Object { $_.ProcessId }"],
                           capture_output=True, text=True).stdout.split()
    return bool(lines)


def detach(*command):
    line = " ".join(f'"{part}"' for part in command)
    call("powershell", "-NoProfile", "-Command",
         f"Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{{CommandLine = '{line}'; "
         f"CurrentDirectory = '{REPO}'}} | Out-Null", quiet=True)


def queue_tool(*arguments):
    return call(PYTHON, "tools/earth_moon_queue.py", *arguments, quiet=True)


def refresh():
    record = json.loads(queue_tool("refresh", QUEUE))
    print("refresh", {k: v for k, v in record.items() if k in ("snapshot", "counts", "verdicts")}, flush=True)
    return record


def sync_engine():
    """Bring the runner's private solver copy up to date with the worktree."""
    sums, lines, changed = QUEUE / "engine" / "SHA256SUMS", [], []
    names = [line.split(" *")[1] for line in sums.read_text().splitlines()]
    library = TREE / "tools/native/earth_moon_planar.dll"
    code = TREE / "tools/native/earth_moon_planar.cpp"
    if not library.is_file() or library.stat().st_mtime < code.stat().st_mtime:
        call("cmd", "/c", str(TREE / "tools/native/build.bat"), quiet=True)
    names += [name for name in ("tools/earth_moon_planar.py", "tools/native/earth_moon_planar.dll") if name not in names]
    for name in names:
        source = TREE / name
        target = QUEUE / "engine" / name
        if source.is_file() and target.name.startswith("earth_moon_"):
            body = source.read_bytes()
            if not target.is_file() or body.replace(b"\r\n", b"\n") != target.read_bytes().replace(b"\r\n", b"\n"):
                target.parent.mkdir(exist_ok=True)
                shutil.copyfile(source, target)
                changed.append(name)
        lines.append(f"{sha256(target.read_bytes()).hexdigest()} *{name}")
    sums.write_text("\n".join(lines) + "\n", newline="\n")
    print("engine files updated:", changed, flush=True)


def main():
    if call("git", "status", "--porcelain", "--", "tools", quiet=True):
        raise SystemExit("uncommitted changes in tools/; commit them first")
    call("git", "fetch", "-q", "origin", quiet=True)
    if call("git", "log", "--oneline", "origin/main..HEAD", quiet=True):
        call("git", "-c", "core.editor=true", "merge", "-q", "origin/main", quiet=True)
    else:
        call("git", "merge", "-q", "--ff-only", "origin/main", quiet=True)
    evidence_found = QUEUE / "LOWER-BOUND-EVIDENCE.json"
    if evidence_found.exists():
        raise SystemExit("LOWER-BOUND EVIDENCE is waiting: replay it independently and tell the owner first")
    queue_tool("stop", QUEUE)
    for _ in range(60):
        if not running():
            break
        time.sleep(5)
    else:
        raise SystemExit("the rounds run did not stop within five minutes")
    try:
        refresh()
        call(PYTHON, f"{VERDICTS}/prescreen.py", "find", QUEUE)
        refresh()
        sync_engine()
    finally:
        detach(PYTHON.with_name("pythonw.exe"), QUEUE / "launch-rounds.py")
        print("rounds run started again", flush=True)
    ladders = sorted({str(Path(name).parent) for name in call("git", "ls-files", quiet=True).splitlines()
                      if Path(name).parent.name.endswith("subgraph-ladder") and name.endswith(".json")})
    print("ladders posted:", ladders, flush=True)
    if ladders:
        detach(PYTHON.with_name("pythonw.exe"), QUEUE / "run-ladders.py", *ladders)
    call(PYTHON, f"{VERDICTS}/ledger.py", QUEUE, "--drat-trim", CHECKER, "--workers", "4",
         "--replay-seconds", sys.argv[1] if len(sys.argv) > 1 else "45")
    call(PYTHON, f"{VERDICTS}/common_cores.py", QUEUE)
    call("git", "add", VERDICTS, quiet=True)
    if call("git", "status", "--porcelain", "--", VERDICTS, quiet=True):
        call("git", "commit", "-q", "-m", "Solver verdicts: daily refresh and ledger update\n\n"
             "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>", quiet=True)
    call("git", "fetch", "-q", "origin", quiet=True)
    call("git", "-c", "core.editor=true", "merge", "-q", "origin/main", quiet=True)
    call(*PUSH, quiet=True)
    call("git", "fetch", "-q", "origin", quiet=True)
    print("pushed", call("git", "log", "-1", "--format=%h %s", "origin/main", quiet=True).strip())


if __name__ == "__main__":
    main()
