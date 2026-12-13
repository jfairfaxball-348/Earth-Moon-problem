"""Regenerate DIMACS, compare the digest and replay every DRAT trace."""

import gzip
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent / "2026-12-13-hajos-parents")
)
from three import prove


def verify(args, archive, stream):
    traces = {} if args.generate else json.loads(gzip.decompress(archive.read_bytes()))
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        cnf, proof, core = [
            Path(tmp) / s for s in ("formula.cnf", "check.drat", "core.drat")
        ]

        def check(*flags):
            result = subprocess.run(
                [args.checker.resolve(), cnf, proof, *flags],
                capture_output=True,
                check=False,
                text=True,
                timeout=300,
            )
            lines = result.stdout.splitlines()
            # drat-trim also reports a conflict during input with exit status 1.
            assert "s VERIFIED" in lines and (
                result.returncode == 0
                or (result.returncode == 1 and "c trivial UNSAT" in lines)
            ), (name, result.returncode, result.stdout[-500:], result.stderr[-500:])

        for name, (top, clauses) in stream:
            assert name not in seen
            seen.add(name)
            content = f"p cnf {top} {len(clauses)}\n" + "".join(
                " ".join(map(str, c)) + " 0\n" for c in clauses
            )
            data = content.encode()
            cnf.write_bytes(data)
            digest = hashlib.sha256(data).hexdigest()
            if args.generate:
                raw = prove(clauses)
                proof.write_bytes(raw.encode())
                if core.exists():
                    core.unlink()
                check("-l", core)
                if core.exists() and core.stat().st_size:
                    clean = [
                        line
                        for line in core.read_text().splitlines()
                        if line and line[0] not in "dc"
                    ]
                    if clean and clean[-1] == "0":
                        raw = "\n".join(clean) + "\n"
                traces[name] = [digest, raw]
            sha, raw = traces[name]
            assert digest == sha and raw.splitlines()[-1] == "0"
            proof.write_bytes(raw.encode())
            check()
            if len(seen) % 20 == 0 or len(raw) > 500000:
                print(name, "DRAT verified", len(raw), flush=True)
    assert set(traces) == seen
    if args.generate:
        archive.write_bytes(
            gzip.compress(json.dumps(traces, separators=(",", ":")).encode(), mtime=0)
        )
    print(len(seen), "DRAT VERIFIED")
