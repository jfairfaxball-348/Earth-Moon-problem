// Independent small local audit: exact list-coloring oracle, block-partition oracle,
// and random Gallai block-tree trim checks. No whole-counterexample enumeration.
// Run: node verify_gallai_cones.js
"use strict";
function graphFromBlocks(blocks) {
  let n=1+Math.max(...blocks.flatMap(b=>b.v));
  let sets=Array.from({length:n},()=>new Set());
  for(const b of blocks) {
    const v=b.v;
    if(b.kind==="clique") for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++){sets[v[i]].add(v[j]);sets[v[j]].add(v[i]);}
    else for(let i=0;i<v.length;i++){sets[v[i]].add(v[(i+1)%v.length]);sets[v[(i+1)%v.length]].add(v[i]);}
  }
  return sets.map(s=>[...s]);
}
function blockPartitions(blocks,n) {
 const sol=[];
 function dfs(used,chosen) {
   let v=0;while(v<n&&used.has(v))v++;
   if(v===n){sol.push(chosen.slice());return;}
   for(let i=0;i<blocks.length;i++)if(blocks[i].v.includes(v)&&blocks[i].v.every(x=>!used.has(x))){
     const nu=new Set(used);for(const x of blocks[i].v)nu.add(x);dfs(nu,[...chosen,i]);
   }
 }
 dfs(new Set(),[]);return sol;
}
function listColorable(g,ls) {
 const n=g.length,c=Array(n).fill(-1);
 function dfs(left) {
   if(!left)return true;
   let v=-1,A=[];
   for(let i=0;i<n;i++)if(c[i]===-1){
     const f=ls[i].filter(a=>g[i].every(j=>c[j]!==a));
     if(!f.length)return false;
     if(v===-1||f.length<A.length){v=i;A=f;if(A.length===1)break;}
   }
   for(const a of A){c[v]=a;if(dfs(left-1))return true;}c[v]=-1;return false;
 }
 return dfs(n);
}
function comb(n,k) {
 const out=[];
 function rec(i,a){if(a.length===k){out.push(a);return;}for(let j=i;j<n;j++)rec(j+1,[...a,j]);}
 rec(0,[]);return out;
}
function auditLists(name,blocks,palette) {
 const g=graphFromBlocks(blocks),n=g.length,part=blockPartitions(blocks,n);
 if(part.length>1)throw Error("nonunique partition "+name);
 const predicted=part.length?1+Math.min(...part[0].map(i=>blocks[i].kind==="clique"?blocks[i].v.length-1:2)):1;
 let count=0,badTests=0,max=0,witness=null;
 const domains=g.map(nei=>comb(palette,nei.length+1));
 if(domains.some(d=>!d.length))throw Error("palette too small "+name);
 const lists=[];
 function dfs(i) {
  if(i===n){
    count++;
    // Necessary to be bad: c lies in every list; the oracle verifies without using this shortcut.
    let b=[];
    for(let c=0;c<palette;c++){
      badTests++;
      if(!listColorable(g,lists.map(L=>L.filter(x=>x!==c))))b.push(c);
    }
    if(b.length>max){max=b.length;witness=lists.map(L=>L.slice());}
    if(b.length>predicted)throw Error("capacity false "+JSON.stringify({name,lists,b,predicted}));
    return;
  }
  for(const L of domains[i]){lists[i]=L;dfs(i+1);}
 }
 dfs(0);
 return {name,n,palette,predicted,observed:max,assignments:count,badTests,witness};
}
function rank(M){
 M=M.map(a=>a.slice());let r=0;
 for(let j=0;j<(M[0]?.length||0)&&r<M.length;j++){
  let i=r;while(i<M.length&&Math.abs(M[i][j])<1e-8)i++;
  if(i===M.length)continue;[M[i],M[r]]=[M[r],M[i]];
  const p=M[r][j];for(let k=j;k<M[r].length;k++)M[r][k]/=p;
  for(let u=r+1;u<M.length;u++){const q=M[u][j];for(let k=j;k<M[u].length;k++)M[u][k]-=q*M[r][k];}
  r++;
 }return r;
}
function rowTest(blocks,n,keep=null){
 const verts=keep||Array.from({length:n},(_,i)=>i);
 const A=blocks.map(b=>verts.map(v=>+b.v.includes(v)));
 return {independent:rank(A)===A.length,nonzeroTotal:rank([...A,verts.map(()=>1)])>rank(A)};
}
let seed=0x4ba2b91d;
function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;}
function randomTree(){
 const blocks=[];let n=1;
 const count=1+rng(12);
 for(let i=0;i<count;i++){
  const kind=rng(3)===0?"cycle":"clique",size=kind==="cycle"?5+2*rng(3):2+rng(6),x=rng(n);
  const v=[x];for(let j=1;j<size;j++)v.push(n++);
  blocks.push({kind,v});
 }
 return {blocks,n};
}
function auditRandom(N){
 let partitioned=0,nonpartitionZero=0,trimTests=0,cliqueTrims=0,cycleTrims=0,zeroTotalNoPartExamples=[];
 for(let i=0;i<N;i++){
  const {blocks,n}=randomTree(),P=blockPartitions(blocks,n),rt=rowTest(blocks,n);
  if(P.length>1||!rt.independent)throw Error("block incidence failure");
  if(P.length&&rt.nonzeroTotal)throw Error("partition did not span total");
  if(!P.length&&!rt.nonzeroTotal){
   nonpartitionZero++;
   if(zeroTotalNoPartExamples.length<2)zeroTotalNoPartExamples.push({n,blocks});
  }
  if(!P.length)continue;
  partitioned++;
  const deg=Array(n).fill(0);for(const b of blocks)for(const v of b.v)deg[v]++;
  for(let j=0;j<blocks.length;j++){
   const B=blocks[j],cut=B.v.filter(v=>deg[v]>1);
   if(cut.length>1)continue;
   const x=cut[0]??B.v[0];
   if(!P[0].includes(j))throw Error("leaf not in partition");
   let deleted,newBlocks=blocks.filter((_,i)=>i!==j);
   if(B.kind==="clique"){
    deleted=B.v.filter(v=>v!==x);cliqueTrims++;
   }else{
    let d0=-1;
    for(let a=0;a<B.v.length;a++)if(B.v[a]!==x&&B.v[(a+1)%B.v.length]!==x){d0=a;break;}
    if(d0<0)throw Error("cycle trim not found");
    deleted=[B.v[d0],B.v[(d0+1)%B.v.length]];
    for(let a=0;a<B.v.length;a++){
     const u=B.v[a],v=B.v[(a+1)%B.v.length];
     if(!deleted.includes(u)&&!deleted.includes(v))newBlocks.push({kind:"clique",v:[u,v]});
    }
    cycleTrims++;
   }
   const keep=Array.from({length:n},(_,i)=>i).filter(v=>!deleted.includes(v));
   if(deleted.length>6||!rowTest(newBlocks,n,keep).nonzeroTotal)throw Error("trim false "+JSON.stringify({blocks,j,deleted}));
   trimTests++;
  }
 }
 return {N,partitioned,nonpartitionZero,trimTests,cliqueTrims,cycleTrims,zeroTotalNoPartExamples};
}
const edge=(u,v)=>({kind:"clique",v:[u,v]});
const path=n=>Array.from({length:n-1},(_,i)=>edge(i,i+1));
const examples=[
 ["P2",path(2),3],["P3",path(3),4],["P4",path(4),4],["P5",path(5),4],["P6",path(6),4],
 ["K3",[{kind:"clique",v:[0,1,2]}],4],
 ["C5",[{kind:"cycle",v:[0,1,2,3,4]}],4],
 ["K3+pendant",[{kind:"clique",v:[0,1,2]},edge(2,3)],4],
 ["two triangles sharing cut",[{kind:"clique",v:[0,1,2]},{kind:"clique",v:[2,3,4]}],5],
 ["two triangles joined by bridge",[{kind:"clique",v:[0,1,2]},edge(2,3),{kind:"clique",v:[3,4,5]}],5]
];
const result={localLists:examples.map(x=>auditLists(...x)),random:auditRandom(12000)};
console.log(JSON.stringify(result,null,2));