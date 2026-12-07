#!/usr/bin/env python3
"""Replay a target-level non-biplanarity certificate in certificates/<TAG>/.

certificates/<TAG>/target.json records where the labelled graph comes from:
  source.kind == 'a_log'   : gzip/base64 JSON packet under the heading prefix in
                             research/AI_AGENT_A_SEARCH_LOG.md, then the key path.
  source.kind == 'b_file'  : gzip/base64 JSON file under research/ai-agent-b/, key path.
  source.kind == 'frame'   : Agent C two-probe frame rebuilt by frame_targets.build
                             from Sulanke's K6 v C5 (sulanke11.json) with recorded X/miss.
  source.induced_on        : optional list of ORIGINAL labels; the certified graph is the
                             induced subgraph on them, relabelled 0..k-1 in sorted order.
                             Non-biplanarity then passes to the whole source graph.
Steps:
 1. Rebuild the labelled edge set from committed data and compare with target.edges.
 2. Regenerate the minor-CEGAR CNF from lemmas.json.gz (tools/s025_regen_cnf.py) and
    compare its sha256 with cnf.sha256.
 3. Re-justify every clause on the graph (tools/s025_check_minor_cert.py).
 4. Check proof.drat.gz against the regenerated CNF with an independent DRAT checker
    (drat_check.cpp here, or DRAT_TRIM=/path/to/drat-trim, or DRAT_VIA_WSL=<distro>).
A verified certificate proves only that THIS labelled graph has thickness > 2.
Usage (repository root): python research/ai-agent-c/mission-010-convergence-construction/replay_target_exclusion.py TAG|all
"""
import base64, gzip, hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def es(L):
    return sorted({tuple(sorted(map(int, e))) for e in L})


def follow(d, path):
    for k in path:
        d = d[k]
    return d


def a_packet(prefix, index=0):
    txt = (ROOT / 'research' / 'AI_AGENT_A_SEARCH_LOG.md').read_text(encoding='utf8')
    for part in re.split(r'\n### ', txt):
        if part.startswith(prefix):
            b = re.findall(r'```text\n(.*?)```', part, re.S)[index]
            return json.loads(gzip.decompress(base64.b64decode(''.join(b.split()))))
    raise SystemExit('packet not found: ' + prefix)


def induced(E, labels):
    """Induced subgraph on the listed ORIGINAL labels, relabelled 0..k-1 in sorted order."""
    lab = {v: k for k, v in enumerate(sorted(labels))}
    return es((lab[a], lab[b]) for a, b in E if a in lab and b in lab)


def rebuild(src):
    if 'induced_on' in src:
        inner = dict(src); del inner['induced_on']
        return induced(rebuild(inner), src['induced_on'])
    if src['kind'] == 'a_log':
        return es(follow(a_packet(src['heading'], src.get('block', 0)), src['path']))
    if src['kind'] == 'a_probe_row':          # donor from Agent A packet + one probe
        D = follow(a_packet(src['heading'], src.get('block', 0)), src['path'])
        nd = D['n']
        return es([tuple(e) for e in D['edges']] + [(v, nd) for v in range(nd) if v not in src['omit']])
    if src['kind'] == 'b_file':
        raw = (ROOT / 'research' / 'ai-agent-b' / src['file']).read_text()
        return es(follow(json.loads(gzip.decompress(base64.b64decode(raw))), src['path']))
    if src['kind'] == 'frame':
        import frame_targets
        D = json.loads((HERE / src['donor']).read_text())
        t = len(src['X'])
        T = frame_targets.build([D] * t, src['X'], src['miss'])
        return es(T['edges'])
    raise SystemExit('unknown source kind')


def drat_cmd(cnf, proof, td):
    if os.environ.get('DRAT_TRIM'):
        return [os.environ['DRAT_TRIM'], str(cnf), str(proof)]
    if os.environ.get('DRAT_VIA_WSL'):
        def w(p):
            p = str(p).replace('\\', '/')
            return '/mnt/' + p[0].lower() + p[2:]
        sh = (f'g++ -O2 -std=c++17 -o /tmp/drat_check_m010 {w(HERE / "drat_check.cpp")} && '
              f'/tmp/drat_check_m010 {w(cnf)} {w(proof)}')
        return ['wsl', '-d', os.environ['DRAT_VIA_WSL'], '--', 'bash', '-c', sh]
    exe = Path(td) / 'drat_check'
    subprocess.run(['g++', '-O2', '-std=c++17', '-o', str(exe), str(HERE / 'drat_check.cpp')], check=True)
    return [str(exe), str(cnf), str(proof)]


def main(tag):
    C = HERE / 'certificates' / tag
    meta = json.loads((C / 'target.json').read_text())
    rec = es(l.split() for l in (C / 'target.edges').read_text().split('\n') if l.strip())
    assert rebuild(meta['source']) == rec, 'target edge file does not match its committed source'
    n = meta['n']
    assert len(rec) == meta['m'] and max(max(e) for e in rec) < n
    print(f'{tag}: {n}/{len(rec)} rebuilt from {meta["source"]["kind"]} source')
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 't.lemmas.json').write_bytes(gzip.decompress((C / 'lemmas.json.gz').read_bytes()))
        cnf = td / 't.cnf'
        subprocess.run([sys.executable, str(ROOT / 'tools' / 's025_regen_cnf.py'),
                        str(C / 'target.edges'), str(td / 't.lemmas.json'), str(cnf)],
                       capture_output=True, text=True, check=True)
        sha = hashlib.sha256(cnf.read_bytes()).hexdigest()
        assert sha == (C / 'cnf.sha256').read_text().split()[0], ('cnf hash', sha)
        print('CNF regenerated, sha256', sha)
        out = subprocess.run([sys.executable, str(ROOT / 'tools' / 's025_check_minor_cert.py'),
                              str(C / 'target.edges'), str(td / 't')],
                             capture_output=True, text=True, check=True).stdout
        assert 'ALL_CLAUSES_JUSTIFIED' in out, out
        print(out.strip().splitlines()[-1][:160])
        proof = td / 'proof.drat'
        proof.write_bytes(gzip.decompress((C / 'proof.drat.gz').read_bytes()))
        res = subprocess.run(drat_cmd(cnf, proof, td), capture_output=True, text=True)
        print(res.stdout.strip())
        assert 's VERIFIED' in res.stdout
    print(f'VERIFIED: {tag} ({n}/{len(rec)}) is not biplanar.')


if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else 'all'
    tags = sorted(p.name for p in (HERE / 'certificates').iterdir()
                  if (p / 'target.json').exists()) if arg == 'all' else [arg]
    for t in tags:
        main(t)
