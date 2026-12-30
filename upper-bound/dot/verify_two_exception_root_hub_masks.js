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
// Local exact private-clique pattern abstraction and simultaneous seed/residual mask solver.


function opts(pool) {
 const n=pool.length,pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 const eid=(u,v)=>pairs.findIndex(([a,b])=>a===Math.min(u,v)&&b===Math.max(u,v));
 const types=[{cost:2,U:0,choices:[],cnt:Array(n).fill(0),reps:[],name:"cheap"}];
 for(let k=0;k<3;k++)types.push({cost:6,U:0,choices:[0,1,2].filter(j=>j!==k).map(j=>[j,-1]),cnt:Array(n).fill(0),reps:[],name:"broad"});
 const map=new Map;
 for(let U=1;U<(1<<n);U++)if(pop(U)>=2)for(let a=1;a<pop(U);a++){
  const rows=[];for(let s=U;s;s=(s-1)&U)if(pop(s)===a)rows.push(s);
  const C=[];
  function gen(pos){
   if(C.length>=3){
    let or=0,and=(1<<n)-1;for(const s of C){or|=s;and&=s}
    if(or===U&&!and){
     const cnt=Array(n).fill(0);for(const s of C)for(let j=0;j<n;j++)if(s>>j&1)cnt[j]++;
     const rep=new Set;
     for(const s of C)for(const t of C)if(s!==t){
      let A=s&~t,B=t&~s;for(let u=0;u<n;u++)if(A>>u&1){let mask=0n;for(let v=0;v<n;v++)if(B>>v&1)mask|=1n<<BigInt(eid(u,v));rep.add(mask)}
     }
     let reps=[...rep].map(String).sort();let key=[C.length,U,cnt.join(),reps.join()].join("|");
     if(!map.has(key))map.set(key,{cost:C.length,U,choices:pool.flatMap((v,i)=>(U>>i&1)&&v.label>=0?[[v.label,i]]:[]),cnt,reps:[...rep],name:key});
    }
   }
   if(C.length===6)return;
   for(let j=pos;j<rows.length;j++){
    const x=rows[j];if(C.length>=2&&C[C.length-1]===x&&C[C.length-2]===x)continue;C.push(x);gen(j);C.pop();
   }
  }
  gen(0)
 }
 const all=[...map.values()];
 // Dominance by harder local type for identical U: greater trim cost,
 // smaller contacts, subset of residual repairs.
 for(const v of all){if(all.some(w=>w!==v&&w.U===v.U&&w.cost>=v.cost&&w.cnt.every((c,i)=>c<=v.cnt[i])&&w.reps.every(e=>v.reps.includes(e))))continue;types.push(v)}
 return {types,pairs}
}
function strongCheck(a,r,pool,full=false){
 if(r<=1&&a<=3)return {good:true};
 if(a>5||r>3||pool.length>4)return {good:false,skip:true};
 const {types,pairs}=opts(pool),n=pool.length,C=[];let tried=0,bad=null;
 function possible(){
  let pick=[],used=[],cnt=Array(n).fill(0);
  function dfs(i,loss,edges,vertices){
   if(loss>9-a||(edges!==0n&&loss>7-a))return false;
   if(i===C.length){
    let centers=(1<<n)-1,deg=Array(n).fill(0);
    for(let j=0;j<pairs.length;j++)if(edges>>BigInt(j)&1n){const [u,v]=pairs[j];centers&=(1<<u)|(1<<v);deg[u]++;deg[v]++;}
    if(edges!==0n&&!centers)return false;
    return deg.every((d,j)=>!d||d<=cnt[j]-(pool[j].low11?0:pool[j].label>=0?1:0));
   }
   const c=C[i];if(dfs(i+1,loss+c.cost,edges,vertices))return true;
   for(let j=0;j<n;j++)cnt[j]+=c.cnt[j];
   for(let [l,u] of c.choices){
    if(u===-1)u=n+i;
    if(u<n&&(vertices>>u&1))continue;
    if(used[l]!==undefined&&used[l]!==u)continue;
    const old=used[l];used[l]=u;pick.push(u);if(dfs(i+1,loss,edges,vertices)){pick.pop();used[l]=old;for(let j=0;j<n;j++)cnt[j]-=c.cnt[j];return true;}pick.pop();used[l]=old;
   }
   for(const e of c.reps){
    let v=0,center=(1<<n)-1,E=edges|e;
    for(let j=0;j<pairs.length;j++)if((E>>BigInt(j))&1n){const [u,w]=pairs[j];v|=(1<<u)|(1<<w);center&=(1<<u)|(1<<w)}
    if(!center||pick.some(u=>u<n&&(v>>u&1)))continue;
    if(dfs(i+1,loss,E,v)){for(let j=0;j<n;j++)cnt[j]-=c.cnt[j];return true;}
   }
   for(let j=0;j<n;j++)cnt[j]-=c.cnt[j];return false;
  }
  return dfs(0,0,0n,0)
 }
 function rec(i){if(C.length===r){tried++;if(possible())return true;bad=C.map(c=>({...c,reps:c.reps.map(String)}));return false}for(let j=i;j<types.length;j++){C.push(types[j]);if(!rec(j))return false;C.pop()}return true}
 const good=rec(0);return {good,tried,nTypes:types.length,bad}
}

// Three x+y=2 cases, canonical local tuples shared across all.
const results=[],enhanced=new Map;
function normalizePool(pool){
 const order=[0,1,2].sort((a,b)=>{
 const f=j=>pool.filter(x=>x.label===j&&x.low11).length*10+pool.filter(x=>x.label===j&&!x.low11).length;
 return f(a)-f(b)
 });
 return pool.map(x=>({label:x.label<0?-1:order.indexOf(x.label),low11:x.low11})).sort((a,b)=>a.label-b.label||Number(a.low11)-Number(b.low11))
}
for(const [x,y] of [[2,0],[1,1],[0,2]]){
 const counts=Array(16).fill(0),repeats=Array(16).fill(0),repeatTypes=Array.from({length:15},(_,i)=>i+1).filter(i=>pop(i)>=2);
 let multisets=0,allocations=0,firstStageBad=[],secondStageBad=[];
 for(let b=0;b<=Math.floor((12+y-x)/2);b++){
  const M=12+y-x-2*b;
  function evaluate(){
   multisets++;const a=[0,0,0,0],p=[0,0,0,0],single=Array.from({length:4},()=>[0,0,0]),pools=Array.from({length:4},()=>[]);
   for(let s=1;s<16;s++)if(counts[s]+repeats[s])for(let h=0;h<4;h++){
    if(s>>h&1)a[h]+=counts[s]+repeats[s];
    const other=[0,1,2,3].filter(j=>j!==h),miss=other.filter(j=>!(s>>j&1));
    if(miss.length<=1){const label=miss.length?other.indexOf(miss[0]):-1;
      if(!miss.length)p[h]+=counts[s]+repeats[s];else single[h][label]+=counts[s]+repeats[s];
      for(let k=0;k<counts[s];k++)pools[h].push({label,low11:false});for(let k=0;k<repeats[s];k++)pools[h].push({label,low11:true});
    }
   }
   const bs=[];
   function allocate(h,left){if(h===4){allocations++;if(!a.some((v,i)=>guarantee(v,v+bs[i],p[i],single[i])))firstStageBad.push({b,a,bs:bs.slice(),pools:pools.map(x=>x.slice())});return;}
    for(let t=0;t<=Math.min(a[h],left);t++){bs.push(t);allocate(h+1,left-t);bs.pop()}
   }
   allocate(0,b);
  }
  function genV(s,left){if(s===16){if(left===0)evaluate();return}for(let c=0;c*pop(s)<=left;c++){counts[s]=c;genV(s+1,left-c*pop(s))}counts[s]=0;}
  function genR(i,left){if(i===repeatTypes.length){if(left===0)genV(1,M);return}const s=repeatTypes[i];for(let k=0;k*(pop(s)-1)<=left;k++){repeats[s]=k;genR(i+1,left-k*(pop(s)-1))}repeats[s]=0;}
  genR(0,x);
 }
 for(const z of firstStageBad){let found=false;for(let h=0;h<4&&!found;h++)if(z.a[h]<=3){
  const pool=normalizePool(z.pools[h]),key=[z.a[h],z.a[h]+z.bs[h],JSON.stringify(pool)].join("|");
  if(!enhanced.has(key))enhanced.set(key,strongCheck(z.a[h],z.a[h]+z.bs[h],pool));
  if(enhanced.get(key).good)found=true;
 }if(!found)secondStageBad.push(z)}
 if(secondStageBad.length)throw Error(JSON.stringify(secondStageBad[0]));
 results.push({x,y,multisets,allocations,simpleUnresolved:firstStageBad.length,unresolved:secondStageBad.length});
}
console.log(JSON.stringify({results,simpleBudgetTuples:memo.size,enhancedTuples:[...enhanced].map(([key,val])=>({key,tried:val.tried,nTypes:val.nTypes,good:val.good})),allPassed:true},null,2));
