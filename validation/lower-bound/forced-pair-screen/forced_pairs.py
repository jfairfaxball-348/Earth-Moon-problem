"""A sound, split-free screen for finite simple labelled graphs.

Positive certificates are checked without running the search. No hit is not
a biplanarity verdict. Global density and K9 are immediate cases.
"""
import argparse
from collections import deque
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys


def bits(x):
    while x:
        b = x & -x
        x ^= b
        yield b.bit_length() - 1


def edge(a, b):
    return (a, b) if a < b else (b, a)


class Graph:
    def __init__(self, n, edges):
        if type(n) is not int or n < 0:
            raise ValueError("n must be a nonnegative integer")
        self.n = n
        self.full = (1 << n) - 1
        self.adj = [0] * n
        self.edges = set()
        for u, v in edges:
            if type(u) is not int or type(v) is not int or not (0 <= u < n and 0 <= v < n) or u == v:
                raise ValueError("invalid edge or label")
            if edge(u, v) in self.edges:
                raise ValueError("duplicate edge")
            self.edges.add(edge(u, v))
            self.adj[u] |= 1 << v
            self.adj[v] |= 1 << u

    def digest(self):
        return sha256(json.dumps([self.n, sorted(self.edges)], separators=(",", ":")).encode()).hexdigest()

    def mask(self, labels):
        L = list(labels)
        if any(type(u) is not int or not 0 <= u < self.n for u in L) or len(set(L)) != len(L):
            raise ValueError("invalid certificate vertex set")
        return sum(1 << u for u in L)

    def m(self, U):
        return sum((self.adj[u] & U).bit_count() for u in bits(U)) // 2

    def core(self, U, degree, keep=0):
        while True:
            bad = sum(1 << v for v in bits(U & ~keep) if (self.adj[v] & U).bit_count() < degree)
            if not bad:
                return U
            U ^= bad

    def cliques(self, U, k):
        if k == 0:
            yield ()
            return
        if U.bit_count() < k:
            return
        if k >= 3:
            U = self.core(U, k - 1)
        while U.bit_count() >= k:
            b = U & -U
            U ^= b
            u = b.bit_length() - 1
            for Q in self.cliques(U & self.adj[u], k - 1):
                yield (u,) + Q


class Dinic:
    def __init__(self, n):
        self.a = [[] for _ in range(n)]

    def add(self, u, v, w, reverse=0):
        a, b = self.a[u], self.a[v]
        a.append([v, len(b), w])
        b.append([u, len(a)-1, reverse])

    def cut_source(self, s, t, huge):
        A = self.a
        n = len(A)
        while True:
            h = [-1] * n
            h[s] = 0
            Q = [s]
            for u in Q:
                for v, j, c in A[u]:
                    if c and h[v] < 0:
                        h[v] = h[u] + 1
                        Q.append(v)
            if h[t] < 0:
                return set(Q)
            J = [0] * n

            def send(u, f):
                if u == t:
                    return f
                while J[u] < len(A[u]):
                    a = A[u][J[u]]
                    v, j, c = a
                    if c and h[v] == h[u] + 1:
                        pushed = send(v, min(f, c))
                        if pushed:
                            a[2] -= pushed
                            A[v][j][2] += pushed
                            return pushed
                    J[u] += 1
                return 0

            while send(s, huge):
                pass


def euler_witness(g, U, a, b):
    """Exact induced-subset optimizer among sets containing both endpoints.

    Scale 2m−12h by B>n and add h to favor larger sets on ties. The two
    endpoints alone score at baseline 2m−12h=−24 when nonadjacent.
    """
    pin = (1 << a) | (1 << b)
    U = g.core(U, 6, pin)
    V = list(bits(U))
    h = len(V)
    if h < 11:  # No simple graph of order 3..10 reaches 6h−12 edges.
        return None
    if g.m(U) >= 6*h - 12:
        return V
    z = {u: i for i, u in enumerate(V)}
    s, t = h, h + 1
    B = h + 1
    D = Dinic(h + 2)
    M = 1
    for u in V:
        d = (g.adj[u] & U).bit_count()
        w = B*(d - 12)+1
        D.add(s, z[u], w) if w > 0 else D.add(z[u], t, -w)
        M += abs(w)
        for v in bits(g.adj[u] & U & ~((1 << (u+1)) - 1)):
            D.add(z[u], z[v], B, B)
            M += 2*B
    D.add(s, z[a], M)
    D.add(s, z[b], M)
    side = D.cut_source(s, t, M)
    W = [v for v in V if z[v] in side]
    return W if len(W) >= 3 and g.m(g.mask(W)) >= 6*len(W)-12 else None


def screen(n, edges, *, support_budget=384, flow_budget=64):
    g = Graph(n, edges)
    metadata = dict(graph_sha256=g.digest(), n=n, edges=len(g.edges))
    def closed(c):
        verify(n, g.edges, c)
        return dict(metadata, verdict="NOT-BIPLANAR", certificate=c)
    if n >= 3 and len(g.edges) > 6*n - 12:
        return closed(dict(rule="euler", vertices=list(range(n))))
    dense = g.core(g.full, 6)
    if dense.bit_count() >= 12 and g.m(dense) > 6*dense.bit_count()-12:
        return closed(dict(rule="euler", vertices=list(bits(dense))))
    q = next(g.cliques(g.full, 9), None)
    if q is not None:
        return closed(dict(rule="K9", vertices=list(q)))
    # First collect clique supports once. The support budget limits possible
    # K9-minus-edge target supports, never applies to certificate replay.
    W = []
    limited = False
    for a, b in combinations(range(n), 2):
        if (a, b) in g.edges:
            continue
        N = g.adj[a] & g.adj[b]
        if N.bit_count() < 7:
            continue
        for C in g.cliques(N, 7):
            if support_budget >= 0 and len(W) >= support_budget:
                limited = True
                break
            W.append((a,b,C))
        if limited:
            break
    nflow = 0
    flow_limited = False
    cache = {}

    def walk(a, b, S, enable_flow):
        nonlocal nflow, flow_limited
        U = g.full ^ g.mask(S)
        target = (b, 0), (b, 1)
        found = {(a,0): None}
        todo = deque([(a,0)])
        L = list(bits(U))
        # Prune dead vertices for every density witness on this outside domain.
        # A set certifying >=6h−12 has a 6-core unless some smaller set
        # is already overfull (still a certificate). Endpoint pinning keeps
        # exact discovery for the attempted pair; no global core is assumed.
        while todo:
            u, cost = state = todo.popleft()
            if state in target:
                legs = []
                while found[state] is not None:
                    state, leg = found[state]
                    legs.append(leg)
                return list(reversed(legs))
            if cost == 0:
                for v in bits(g.adj[u] & U):
                    nxt = (v,1)
                    if nxt not in found:
                        found[nxt] = (state, dict(a=u,b=v,kind="real"))
                        todo.append(nxt)
            for v in L:
                nxt = (v,cost)
                if u == v or nxt in found or edge(u,v) in g.edges:
                    continue
                lo,hi = edge(u,v)
                key = (U,lo,hi,False)
                if key not in cache:
                    C = next(g.cliques(g.adj[u]&g.adj[v]&U,7),None)
                    cache[key] = None if C is None else ("K9", [lo,hi,*C])
                arc = cache[key]
                if arc is None and enable_flow and U.bit_count() >= 11:
                    key = (U,lo,hi,True)
                    if key not in cache:
                        if flow_budget >= 0 and nflow >= flow_budget:
                            flow_limited = True
                        else:
                            nflow += 1
                            H = euler_witness(g,U,lo,hi)
                            cache[key] = None if H is None else ("euler",H)
                    arc = cache.get(key)
                if arc is not None:
                    k,H = arc
                    found[nxt] = (state,dict(a=u,b=v,kind=k,vertices=H))
                    todo.appendleft(nxt)
        return None

    for enable_flow in (False, True):
        if enable_flow and not flow_budget:
            break
        for a,b,S in W:
            L = walk(a,b,S,enable_flow)
            if L is not None:
                return closed(dict(rule="forced-walk", a=a,b=b,support=sorted([a,b,*S]),legs=L))
            if enable_flow and flow_budget >= 0 and nflow >= flow_budget:
                flow_limited = True
                break
    return dict(metadata, verdict="NO-CERTIFICATE", supports=len(W),
                support_budget_reached=limited, euler_flows=nflow,
                euler_budget_reached=flow_limited)


def verify(n, edges, certificate):
    g = Graph(n, edges)
    c = certificate
    if "certificate" in c:
        if c.get("graph_sha256") != g.digest():
            raise ValueError("certificate belongs to another labelled graph")
        c = c["certificate"]
    kind = c["rule"]
    if kind in ("euler","K9"):
        U = g.mask(c["vertices"])
        h = U.bit_count()
        ok = h >= 3 and g.m(U) > 6*h-12 if kind=="euler" else h == 9 and g.m(U)==36
        if not ok:
            raise ValueError("bad direct certificate")
        return True
    if kind != "forced-walk":
        raise ValueError("unknown proof rule")
    a,b = c["a"],c["b"]
    ends = g.mask([a,b])
    S = g.mask(c["support"])
    if S.bit_count()!=9 or ends&S!=ends or edge(a,b) in g.edges or g.m(S)!=35:
        raise ValueError("bad K9-minus-edge support")
    forbid = S ^ ends
    u = a
    cost = 0
    for leg in c["legs"]:
        v = leg["b"]
        U = g.mask([u,v])
        if leg["a"] != u or U&forbid:
            raise ValueError("discontinuous walk or forbidden vertex")
        k = leg["kind"]
        if k == "real":
            if edge(u,v) not in g.edges:
                raise ValueError("missing real edge")
            cost += 1
        else:
            H = g.mask(leg["vertices"])
            if H&forbid or H&U!=U or edge(u,v) in g.edges:
                raise ValueError("bad forced-pair domain or endpoints")
            h = H.bit_count()
            ok = (h==9 and g.m(H)==35) if k=="K9" else (h>=3 and g.m(H)+1>6*h-12) if k=="euler" else False
            if not ok:
                raise ValueError("bad forced-pair certificate")
        u = v
    if u!=b or cost>1:
        raise ValueError("not the requested at-most-one-real-edge walk")
    return True


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["screen","verify"])
    p.add_argument("graph",type=Path)
    p.add_argument("certificate",type=Path,nargs="?")
    p.add_argument("--support-budget",type=int,default=384,help="-1 for unlimited")
    p.add_argument("--flow-budget",type=int,default=64,help="-1 for unlimited; 0 for clique only")
    args=p.parse_args()
    d=json.loads(args.graph.read_text())
    if args.mode=="verify":
        if args.certificate is None:
            p.error("verify requires certificate file")
        verify(d["n"],d["edges"],json.loads(args.certificate.read_text()))
        print("VERIFIED NOT-BIPLANAR")
    else:
        print(json.dumps(screen(d["n"],d["edges"],support_budget=args.support_budget,flow_budget=args.flow_budget),sort_keys=True))
if __name__=="__main__": main()
