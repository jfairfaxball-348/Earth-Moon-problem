#!/usr/bin/env node
// Verify ONLY finite high-incidence and local mask-choice budgets in
// FOUR_HIGH_UNIQUE_ROOTS_EXCLUSION.md, not any bound on the order of G.
// Run: node verify_unique_root_hub_masks.js
"use strict";
const pop = x => x.toString(2).replace(/0/g, "").length;
const memo = new Map();
function abstractTypes(p, single) {
  const pool = [...Array(p).fill(-1),
    ...single.flatMap((n,j)=>Array(n).fill(j))];
  const types = [{name:"cheap",cost:2,choices:[],res:false}];
  // A broad representative may be assigned either of TWO colors.
  for(let k=0;k<3;k++) types.push({name:"broad-"+k,cost:6,
      choices:[0,1,2].filter(j=>j!==k).map(j=>[j,"own"]),res:false});
  // If no broad representative, all asymmetric vertices in this
  // component are in this fixed pool of actual narrow/incompatible vertices.
  for(let S=1;S<(1<<pool.length);S++) {
    const U=pool.map((label,id)=>[label,id]).filter(([l,id])=>S>>id&1);
    if(U.length<2)continue;
    // Equal-size patterns, no triple identical, so <=4 private
    // vertices on a two-vertex asymmetry pool; <=6 is generic leaf cost.
    types.push({name:"pool-"+S,cost:U.length===2?4:6,
      choices:U.filter(([l])=>l>=0),
      res:p<=3&&U.every(([l])=>l===-1)});
  }
  return types;
}
function possible(C,m) {
  // Exhaustively assign each component either trim (T), residual
  // edge repair (R), or one of its actual high-compatible seed choices.
  // Use at most one representative per color, but it can pay
  // several components via the same vertex.
  const ops=C.map((c,i)=>[
    {kind:"T",loss:c.cost},
    ...(c.res?[{kind:"R"}]:[]),
    ...c.choices.map(([label,id])=>({kind:"M",label,id:id==="own"?"own"+i:id}))]);
  const choice=[];
  function visit(i) {
    if(i===C.length) {
      const loss=choice.reduce((s,j)=>s+(j.loss||0),0),
             residual=choice.filter(j=>j.kind==="R").length;
      if(loss>9-m||residual>2||(residual&&loss>7-m))return false;
      for(let a=0;a<choice.length;a++)for(let b=a+1;b<choice.length;b++)
        if(choice[a].kind==="M"&&choice[b].kind==="M"&&
           choice[a].label===choice[b].label&&choice[a].id!==choice[b].id)return false;
      return true;
    }
    for(const op of ops[i]){choice.push(op);if(visit(i+1))return true;choice.pop();}
    return false;
  }
  return visit(0);
}
function guarantee(m,r,p,single) {
  // r is maximum run-components other than all-high-page exception
  // (single component there, directly trim). For r<=1, m<=1 by definition.
  if(r<=1) return true;
  if(r>3||m>3) return false;
  const key=[m,r,p,...single].join(",");
  if(memo.has(key))return memo.get(key);
  const T=abstractTypes(p,single), C=[];
  // Duplicate component types permitted. Pad fewer-than-r components
  // with dummy cheap components, which only make the budget harder.
  function check(i) {
    if(C.length===r)return possible(C,m);
    for(let k=i;k<T.length;k++){C.push(T[k]);if(!check(k))return false;C.pop();}
    return true;
  }
  const result=check(0);memo.set(key,result);return result;
}
// Extension x=1,y=0: exactly one degree11 root has two high neighbors.
// Target T_h only UNIQUE-h degree11 neighbors (exclude repeated root).
// Enumerate its six possible high-neighbor pairs (no symmetry assumed).
const counts=Array(16).fill(0);let multisets=0,allocations=0,unresolved=[];
for(let repeat=1;repeat<16;repeat++)if(pop(repeat)===2)
for(let b=0;b<=5;b++){
 const M=11-2*b;
 function check(){
  multisets++;
  const a=[0,0,0,0],p=[0,0,0,0],single=Array.from({length:4},()=>[0,0,0]);
  for(let s=1;s<16;s++){
   const multiplicity=counts[s]+(s===repeat?1:0);
   if(!multiplicity)continue;
   for(let h=0;h<4;h++){
    if(s>>h&1)a[h]+=multiplicity;
    const other=[0,1,2,3].filter(j=>j!==h),miss=other.filter(j=>!(s>>j&1));
    if(!miss.length)p[h]+=multiplicity;
    if(miss.length===1)single[h][other.indexOf(miss[0])]+=multiplicity;
   }
  }
  const bs=[];
  function allocate(h,left){
   if(h===4){
    allocations++;
    if(a.every((v,i)=>!guarantee(v,v+bs[i],p[i],single[i])))
       unresolved.push({repeat,b,counts:counts.slice(),a,p,single,bs:bs.slice()});
    return;
   }
   for(let t=0;t<=Math.min(a[h],left);t++){bs.push(t);allocate(h+1,left-t);bs.pop();}
  }
  allocate(0,b);
 }
 function gen(s,left){
  if(s===16){if(left===0)check();return}
  for(let c=0;c*pop(s)<=left;c++){counts[s]=c;gen(s+1,left-c*pop(s));}
  counts[s]=0;
 }
 gen(1,M);
}
if(unresolved.length)throw Error("Unresolved x=1 incidence assignment "+JSON.stringify(unresolved[0]));
console.log(JSON.stringify({x:1,y:0,multisets,allocations,budgetTuples:memo.size,allPatterns:true},null,2));