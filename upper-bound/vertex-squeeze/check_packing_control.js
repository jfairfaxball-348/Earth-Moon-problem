#!/usr/bin/env node
// Replay the saved 42-vertex negative control; no dependencies.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const x = JSON.parse(fs.readFileSync(path.resolve(__dirname,
  '../../validation/degree11_witness.json'), 'utf8'));
const n = x.num_vertices, pages = [x.edges_part1, x.edges_part2],
  E = pages.flat(), N = Array.from({length:n}, () => new Set());
const key = (a,b) => [Math.min(a,b), Math.max(a,b)].join(',');
for (const [a,b] of E) {
  assert(a !== b && a >= 0 && b >= 0 && a < n && b < n);
  N[a].add(b); N[b].add(a);
}
assert.equal(new Set(E.map(e => key(...e))).size, E.length);
assert(E.every(([a,b]) => x.coloring[a] !== x.coloring[b]));
assert(new Set(x.coloring).size <= 7);

// Verify actual planar rotations using connected orientable sphere embeddings.
const faces = [];
for (let i=0; i<2; i++) {
  const R=x.rotations[i];
  const D=new Set(pages[i].flatMap(([a,b]) => [a+','+b,b+','+a]));
  for (let v=0; v<n; v++) {
    assert.equal(new Set(R[v]).size,R[v].length);
    assert(R[v].every(w => D.has(v+','+w)));
    assert.equal(R[v].length,pages[i].filter(e => e.includes(v)).length);
  }
  let seen=new Set(), f=0;
  for (const d of D) {
    if (seen.has(d)) continue;
    f++; let c=d;
    do {
      seen.add(c);
      const [a,b]=c.split(',').map(Number), r=R[b];
      c=b+','+r[(r.indexOf(a)+1)%r.length];
    } while (c!==d && !seen.has(c));
    assert.equal(c,d);
  }
  assert.equal(seen.size,D.size);
  const reached=new Set([0]), queue=[0];
  for(const v of queue) for(const w of R[v]) if(!reached.has(w)){
    reached.add(w); queue.push(w);
  }
  assert.equal(reached.size,n);
  assert.equal(n-pages[i].length+f,2);
  faces.push(f);
}

function core(a,b) {
  const map=u=>u===b?a:u, M=Array.from({length:n},()=>new Set());
  const active=new Set(Array.from({length:n},(_,i)=>i).filter(i=>i!==b));
  for(const [u,w] of E){
    const U=map(u),W=map(w);
    assert(U!==W); M[U].add(W); M[W].add(U);
  }
  while(true){
    const q=[...active].filter(u=>M[u].size<11);
    if(!q.length) break;
    for(const u of q){
      active.delete(u);
      for(const w of M[u]) M[w].delete(u);
      M[u].clear();
    }
  }
  return active;
}

const pairs=new Map();
let incidences=0, additionalCommon=0, roots=0, coverageFailures=0;
for(let v=0;v<n;v++) if(N[v].size===11){
  roots++;
  const B=[...N[v]];
  const cover=new Set(E.filter(([a,b])=>a===v||b===v||
    (N[v].has(a)&&N[v].has(b))).map(e=>key(...e)));
  for(let i=0;i<B.length;i++) for(let j=i+1;j<B.length;j++){
    const [a,b]=[B[i],B[j]].sort((a,b)=>a-b);
    if(N[a].has(b)) continue;
    incidences++;
    if([...N[a]].some(w=>w!==v&&N[b].has(w))) additionalCommon++;
    const k=key(a,b);
    if(!pairs.has(k)) pairs.set(k,core(a,b));
    const K=pairs.get(k);
    assert(!K.has(v));
    // Only original edges with unique quotient preimages can be indispensable.
    const W=new Set(K);
    if(W.has(a)) W.add(b);
    const duplicate=(u,w)=>(u===a||u===b)&&N[a].has(w)&&N[b].has(w);
    for(const [u,w] of E) if(W.has(u)&&W.has(w)&&
      !duplicate(u,w)&&!duplicate(w,u)) cover.add(key(u,w));
    // Explicit 8-colour witness for each rooted pair quotient.
    const col=x.coloring.slice();
    col[a]=col[b]=Math.max(...col)+1;
    assert(E.every(([u,w])=>u===v||w===v||col[u]!==col[w]));
  }
  if(cover.size!==E.length) coverageFailures++;
}
const result={n,edges:E.length,faces,roots,incidences,additionalCommon,
  distinctPairs:pairs.size,emptyCores:[...pairs.values()].filter(K=>!K.size).length,
  coverageFailures};
assert.deepEqual(result,{n:42,edges:240,faces:[80,80],roots:24,
  incidences:899,additionalCommon:853,distinctPairs:506,emptyCores:506,
  coverageFailures:24});
console.log(JSON.stringify(result,null,2));
