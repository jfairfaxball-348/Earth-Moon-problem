"""Optional native replay. Pass a drat-trim executable, then optional five-digit tags."""

import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
S025 = ROOT / "validation/S025"


def replay(tag, record, checker):
    source = S025 / "certs" / f"C5-{tag}"
    edges = source.with_suffix(".edges")
    lemmas = source.with_suffix(".lemmas.json.gz")
    with TemporaryDirectory() as scratch:
        prefix = Path(scratch) / "formula"
        cnf = prefix.with_suffix(".cnf")
        proof = prefix.with_suffix(".drat")
        for archive in [lemmas, source.with_suffix(".drat.gz")]:
            raw = gzip.decompress(archive.read_bytes())
            suffix = ".lemmas.json" if archive == lemmas else ".drat"
            key = "lemmas_json_sha256" if archive == lemmas else "drat_sha256"
            assert hashlib.sha256(raw).hexdigest() == record[key]
            prefix.with_suffix(suffix).write_bytes(raw)
        subprocess.run([sys.executable, ROOT/"tools/s025_regen_cnf.py", edges, lemmas, cnf], check=True)
        assert hashlib.sha256(cnf.read_bytes()).hexdigest() == record["cnf_sha256"]
        subprocess.run([sys.executable, ROOT/"tools/s025_check_minor_cert.py", edges, prefix], check=True)
        checked = subprocess.run([checker, cnf, proof, "-t", "1200"], capture_output=True,
                                 text=True, timeout=1260, check=True)
        lines = checked.stdout.replace("\r", "\n").splitlines()
        if "s VERIFIED" not in lines:
            raise RuntimeError(f"{tag} proof did not verify\n{checked.stdout[-1000:]}")
        print(f"{tag} hash, clause justification and DRAT VERIFIED", flush=True)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) < 2:
        raise SystemExit("python replay_drat.py PATH_TO_DRAT_TRIM [TAG ...] (assertions enabled)")
    records = {r["tag"]: r for r in json.loads((S025/"C5_CERTIFICATES.json").read_text()) if r["certified"]}
    for tag in sys.argv[2:] or sorted(records):
        replay(tag, records[tag], Path(sys.argv[1]).resolve())
