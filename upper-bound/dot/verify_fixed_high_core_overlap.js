// node upper-bound/dot/verify_fixed_high_core_overlap.js
// Independent exhaustive verification of ONE targeted smaller-palette barrier.
// No lower-bound candidate or finite-order exclusion search.
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const C = JSON.parse(fs.readFileSync(path.join(__dirname,'fixed_high_core_overlap_certificate.json'),'utf8'));
const V = C.vertices, n = C.deletion_colouring.length;
const set = new Set(V), adj = Array.from({length:n},()=>new Set());
for(let i=0;i<C.pages.length;i++){
  const O = C.orders[i]; assert.deepEqual([...O].sort((a,b)=>a-b),[...V].sort((a,b)=>a-b));
  const pos=new Map(O.map((v,j)=>[v,j]));
  const E=C.pages[i].map(([a,b])=>{assert(set.has(a)&&set.has(b)&&a!==b);adj[a].add(b);adj[b].add(a);return [Math.min(pos.get(a),pos.get(b)),Math.max(pos.get(a),pos.get(b))]});
  for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){const [a,b]=E[i],[c,d]=E[j];assert(!(a<c&&c<b&&b<d||c<a&&a<d&&d<b),'crossing in outerplanar page');}
}
const H=V.filter(v=>adj[v].size>=5),U=V.filter(v=>adj[v].size<=4);
assert.deepEqual(H,C.high);assert.deepEqual(U,C.low);assert.equal(adj[C.root].size,3);
const full=Array(n).fill(7);
function valid(W,L,f){const s=new Set(W);return W.every(v=>Number.isInteger(f[v])&&f[v]>=0&&f[v]<3&&(L[v]&(1<<f[v]))!==0&&[...adj[v]].every(w=>!s.has(w)||f[w]!==f[v]))}
// Deliberately simple exhaustive recursion, independent of the MRV discovery solver.
function solve(W,L){const order=W.slice().sort((a,b)=>a-b),f=Array(n).fill(-1);let nodes=0;
 function go(i){nodes++;if(i===order.length)return true;let v=order[i];for(let c=0;c<3;c++)if((L[v]&(1<<c))&&![...adj[v]].some(w=>f[w]===c)){f[v]=c;if(go(i+1))return true;f[v]=-1}return false}
 return {sat:go(0),nodes};
}
assert(!solve(V,full).sat);
assert.equal(C.graph_deletion_colourings.length,V.length);
assert.deepEqual(C.graph_deletion_colourings.map(([v])=>v).sort((a,b)=>a-b),V.slice().sort((a,b)=>a-b));
for(const [v,f] of C.graph_deletion_colourings)assert(valid(V.filter(w=>w!==v),full,f));
assert(valid(V.filter(v=>v!==C.root),full,C.deletion_colouring));
const L=Array(n).fill(7);
for(const v of U)for(const h of adj[v])if(H.includes(h))L[v]&=~(1<<C.deletion_colouring[h]);
assert.deepEqual(L,C.lists);
for(let i=0;i<C.cores.length;i++){const B=C.cores[i];assert(!solve(B,L).sat);assert.deepEqual(C.core_deletion_colourings[i].map(([v])=>v).sort((a,b)=>a-b),B.slice().sort((a,b)=>a-b));for(const [v,f] of C.core_deletion_colourings[i])assert(valid(B.filter(w=>w!==v),L,f));}
assert.notDeepEqual(C.cores[0],C.cores[1]);const S=U.filter(v=>solve(U.filter(w=>w!==v),L).sat);assert.deepEqual(S,C.S);
assert(solve(S,L).sat);
let actual=[];for(let m=1;m<(1<<U.length);m++){let W=U.filter((_,i)=>(m>>i)&1);if(!solve(W,L).sat&&W.every(v=>solve(W.filter(w=>w!==v),L).sat))actual.push(W.join(','))}
assert.deepEqual(actual.sort(),C.all_minimal_cores.map(W=>W.join(',')).sort());
console.log(JSON.stringify({vertices:V.length,edges:V.reduce((s,v)=>s+adj[v].size,0)/2,outerplanar_pages:2,critical_palette:3,high:H,root:C.root,cores:C.cores,feasible_vacancies:S,intersection_colourable:true,verified:true}));
