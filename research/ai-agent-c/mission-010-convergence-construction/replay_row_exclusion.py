#!/usr/bin/env python3
"""Replay: row modules of Agent A's two newest exact-ten targets are not biplanar.

 * 82/474 (19:03 UTC packet): donor 19/85 + probe on 16 contacts, omit sets
   {14,9,0} (row 1), {3,2,15} (row 2), {3,2,16} (row 16); modules 20/101.
 * 135/788 (19:00 UTC packet): donor 27/120 + probe on 23 contacts, omit sets
   {26,2,9,16}, {18,25,4,7}, {14,26,6,7}, {18,20,0,1}, {18,9,7,22}; modules 28/143.
Each module is a literal subgraph of its target (checked through the row's own
label map), so both targets are not biplanar.
Usage: replay_row_exclusion.py [TAG|all]   TAG e.g. row-14-9-0 or r28-18-20-0-1

Steps (all from committed data):
 1. Extract Agent A's 19:03 UTC 82-label packet from research/AI_AGENT_A_SEARCH_LOG.md.
 2. Rebuild the 20/101 row graph (donor + probe 19 adjacent to all donor labels
    except 14, 9, 0) and compare it with certificates/row-14-9-0/row.edges.
 3. Check that row 1's literal label map sends every row edge to an edge of the
    82/474 target (so the row is a subgraph of the target).
 4. Regenerate the minor-CEGAR CNF from the recorded lemmas (tools/s025_regen_cnf.py),
    re-justify every clause (tools/s025_check_minor_cert.py: Kuratowski subdivisions
    rechecked as nonplanar; Lemma B/C K9-minor premises rechecked on the graph).
 5. Check the DRAT proof against the regenerated CNF with an independent checker:
    drat_check.cpp (this directory) or drat-trim if DRAT_TRIM is set.
Run from the repository root:  python research/ai-agent-c/mission-010-convergence-construction/replay_row_exclusion.py
Needs NetworkX and python-sat (for tools/biplanar_cegar.py), and g++ or DRAT_TRIM.
"""
import base64, gzip, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def a_packet(heading_prefix):
    txt = (ROOT / 'research' / 'AI_AGENT_A_SEARCH_LOG.md').read_text(encoding='utf8')
    for part in re.split(r'\n### ', txt):
        if part.startswith(heading_prefix):
            b = re.findall(r'```text\n(.*?)```', part, re.S)[0]
            return json.loads(gzip.decompress(base64.b64decode(''.join(b.split()))))
    raise SystemExit('packet not found')


ROWS = {'row-14-9-0': 1, 'row-3-2-15': 2, 'row-3-2-16': 16,
        'r28-26-2-9-16': 0, 'r28-18-25-4-7': 1, 'r28-14-26-6-7': 2,
        'r28-18-20-0-1': 3, 'r28-18-9-7-22': 16}


def main(tag):
    CERT = HERE / 'certificates' / tag
    CNF_SHA = (CERT / 'cnf.sha256').read_text().strip()
    if tag.startswith('row-'):
        g = a_packet('2026-12-07 19:03 UTC | AI Agent A')
    else:
        g = a_packet('2026-12-07 19:00 UTC | AI Agent A')['logical_and_physical']
    D = [tuple(e) for e in g['donor']['edges']]
    nd = g['donor']['n']
    omit = [int(x) for x in tag.split('-')[1:]]
    row = sorted({tuple(sorted(e)) for e in D + [(v, nd) for v in range(nd) if v not in omit]})
    rec = [tuple(map(int, l.split())) for l in (CERT / 'row.edges').read_text().split('\n') if l.strip()]
    assert sorted(rec) == row, 'row edge file mismatch'
    # step 3: the row's own literal label map
    r1 = [r for r in g['rows'] if r['row']['row'] == ROWS[tag]][0]
    assert r1['row']['omit'] == omit
    mp = dict(map(tuple, r1['mapping']))
    T = {tuple(sorted(e)) for e in g['edges']}
    assert len(set(mp.values())) == nd + 1 == len(mp)
    assert all(tuple(sorted((mp[a], mp[b]))) in T for a, b in row), 'row is not a subgraph'
    print(f'{tag}: module {nd + 1}/{len(row)} rebuilt from the packet; injective map into the {g["n"]}/{len(T)} target checked')
    # step 4
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        lem = td / 'row.lemmas.json'
        lem.write_bytes(gzip.decompress((CERT / 'lemmas.json.gz').read_bytes()))
        cnf = td / 'row.cnf'
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 's025_regen_cnf.py'),
                              str(CERT / 'row.edges'), str(lem), str(cnf)],
                             capture_output=True, text=True, check=True).stdout.split()
        sha = hashlib.sha256(cnf.read_bytes()).hexdigest()
        assert sha == CNF_SHA, ('cnf hash', sha)
        print('CNF regenerated, sha256', sha)
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 's025_check_minor_cert.py'),
                              str(CERT / 'row.edges'), str(td / 'row')],
                             capture_output=True, text=True, check=True).stdout
        assert 'ALL_CLAUSES_JUSTIFIED' in out, out
        print(out.strip())
        proof = td / 'proof.drat'
        proof.write_bytes(gzip.decompress((CERT / 'proof.drat.gz').read_bytes()))
        checker = os.environ.get('DRAT_TRIM')
        if checker:
            cmd = [checker, str(cnf), str(proof)]
        elif os.environ.get('DRAT_VIA_WSL'):      # Windows host without g++
            def w(p):
                p = str(p).replace('\\', '/')
                return '/mnt/' + p[0].lower() + p[2:]
            sh = (f'g++ -O2 -std=c++17 -o /tmp/drat_check_m010 {w(HERE / "drat_check.cpp")} && '
                  f'/tmp/drat_check_m010 {w(cnf)} {w(proof)}')
            cmd = ['wsl', '-d', os.environ['DRAT_VIA_WSL'], '--', 'bash', '-c', sh]
        else:
            exe = td / 'drat_check'
            subprocess.run(['g++', '-O2', '-std=c++17', '-o', str(exe), str(HERE / 'drat_check.cpp')], check=True)
            cmd = [str(exe), str(cnf), str(proof)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        print(res.stdout.strip())
        assert 's VERIFIED' in res.stdout
    print(f'VERIFIED: {tag} is not biplanar; Agent A {g["n"]}/{len(T)} target is not biplanar.')


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for tag in (ROWS if arg == 'all' else [arg]):
        main(tag)
