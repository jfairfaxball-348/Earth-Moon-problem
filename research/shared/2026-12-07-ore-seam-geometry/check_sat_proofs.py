#!/usr/bin/env python3
"""Regenerate the independent SAT proofs with an external DRAT checker."""

import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess
import tempfile

from pysat.solvers import Cadical195, Glucose4

from triangle_pages import setup


def replay(exe, conditional):
    cases = [('right', 3, v) for v in (0, 1)] if conditional else [
        ('right', 1, None), ('right', 2, None), ('right', 3, None), ('side', 1, None), ('side', 2, None)]
    for name, arms, isolated in cases:
        removed = [(4, 6), (11, 14)] if conditional else []
        hidden = [(1, 2), *removed] if conditional else []
        target, _, _, _, clauses, nvars, _, _, _ = setup(name, False, arms, removed, hidden, isolated)
        dimacs = f'p cnf {nvars} {len(clauses)}\n'
        dimacs += ''.join(' '.join(map(str, cl)) + ' 0\n' for cl in clauses)
        with tempfile.TemporaryDirectory(prefix='check-ore-') as directory:
            root = Path(directory)
            formula, proof = root / 'panel.cnf', root / 'panel.drup'
            formula.write_text(dimacs)
            solver = Cadical195 if conditional else Glucose4
            with solver(bootstrap_with=clauses, with_proof=True) as s:
                if conditional:
                    rng = random.Random(1)
                    s.set_phases([j if rng.random() > 0.5 else -j for j in range(1, nvars + 1)])
                assert s.solve() is False
                transcript = s.get_proof()
            proof.write_text('\n'.join(transcript) + '\n')
            options = ['-w'] if conditional else ['-w', '-U']
            check = subprocess.run([str(exe), str(formula), str(proof), *options],
                                   capture_output=True, text=True, check=True)
            assert 's VERIFIED' in check.stdout, check.stdout + check.stderr
            yield dict(panel=name, arms=arms, isolated=isolated, n=target['n'], m=len(target['edges']), clauses=len(clauses),
                       formula_sha256=hashlib.sha256(formula.read_bytes()).hexdigest(),
                       proof_sha256=hashlib.sha256(proof.read_bytes()).hexdigest(),
                       proof_lines=len(transcript), verdict='VERIFIED')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('checker', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--conditional', action='store_true')
    a = p.parse_args()
    receipts = []
    for row in replay(a.checker.resolve(), a.conditional):
        receipts.append(row)
        print(row, flush=True)
    a.output.write_text(json.dumps(receipts, indent=2) + '\n')
