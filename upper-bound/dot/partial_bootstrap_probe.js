// Fixed-control audit of partial-payment free-closure propagation.
// Loads existing bootstrap_P29_controls.json and gallai_bootstrap_controls.json.
// Run via node or inject fixtures in hosted V8. No larger-order search.
"use strict";
function sparse6(s){let z=Array.from(s.slice(1),c=>c.charCodeAt(0)-63),n;if(z[0]<63){n=z.shift()}else{z.shift();n=z.shift()*4096+z.shift()*64+z.shift()}let k=0;while(2**k<n)k++;let bits=z.flatMap(a=>Array.from({length:6},(_,i)=>(a>>(5-i))&1)),v=0,g=Array.from({length:n},()=>new Set());
 for(let j=0;j+k<bits.length;){const b=bits[j++];let x=0;for(let i=0;i<k;i++)x=x*2+bits[j++];if(b)v++;if(x>=n||v>=n)break;if(x>v)v=x;else if(v!==x){g[v].add(x);g[x].add(v)}}return g
}
function cycCoeff(e){let C=0;for(let a=0;a<2;a++){let r=a,s=0,ok=true;for(const x of e){r-=x-1;if(r<0||r>1){ok=false;break}s+=r}if(ok&&r===a)C+=s%2?-1:1}return C}
function chordCoeff(e,a,b){if(a===-1)return cycCoeff(e);let p=e.slice(),q=e.slice();p[a]--;q[b]--;return cycCoeff(p)-cycCoeff(q)}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let q=a%b;a=b;b=q}return a}
function normal(P){let d=0n;for(const x of P)d=gcd(d,x);if(d>1n)for(let i=0;i<P.length;i++)P[i]/=d}
function trial(g,layers,root){
 const n=g.length,d=g.map(x=>x.size),deleted=new Uint8Array(n),deg=d.slice(),p=Array(n).fill(0n),records=[];let high=0,annih=0;
 function remove(v){if(d[v]>=13)high++;deleted[v]=1;for(const u of g[v])if(!deleted[u])deg[u]--}
 p[root]=1n;remove(root);records.push({root});
 const agg=v=>{let z=0n;for(const u of g[v])if(deleted[u])z+=p[u];return z};
 function state(){let s=0n,active=0,boundary=0;for(let v=0;v<n;v++)if(deleted[v]){s+=p[v];if(p[v])active++}else if(agg(v))boundary++;return {s:String(s),active,boundary}}
 function terminal(reason){return {root,reason,high,steps:records.length,cycleSteps:records.filter(x=>x.cycle).length,annih,...state(),records}}
 function batch(C){
  const l=C.length;
  let chords=[];for(let i=0;i<l;i++)for(let j=i+2;j<l;j++){if(i===0&&j===l-1)continue;if(g[C[i]].has(C[j]))chords.push([i,j])}
  if(chords.length>1)return null;
  const [a,b]=chords[0]||[-1,-1],t=C.map((_,i)=>1+(i===a||i===b?1:0)),w=C.map(agg);let opts=[];
  if(chords.length){
   let J=t.reduce((z,_,u)=>{let e=t.slice();e[u]--;return z+w[u]*BigInt(chordCoeff(e,a,b))},0n);
   if(J!==0n){records.push({cycle:C,chord:chords[0],annihilator:String(J)});return "annihilator_payment"}
  }
  for(let s=-1;s<l;s++){
   if(chords.length&&s<0||!chords.length&&s>=0)continue;
   let alpha=t.slice();if(s>=0)alpha[s]--;let c=chordCoeff(alpha,a,b);if(!c)continue;
   let v=C.map((_,i)=>-w.reduce((z,x,u)=>{let e=alpha.slice();e[i]++;e[u]--;return z+x*BigInt(chordCoeff(e,a,b))},0n));
   if(c<0){c=-c;v=v.map(x=>-x)}
   opts.push({c,v,s,score:v.filter(x=>x!==0n).length});
  }
  opts.sort((u,v)=>v.score-u.score);if(!opts.length)return null;
  const o=opts[0];for(let v=0;v<n;v++)if(deleted[v])p[v]*=BigInt(o.c);for(let i=0;i<l;i++){p[C[i]]=o.v[i];remove(C[i])}
  normal(p);records.push({cycle:C,chord:chords[0]||null,alpha:o.s,c:o.c,newActive:o.score});
  return "ok"
 }
 for(let round=0;round<n;round++){
  let elig=[];for(let v=0;v<n;v++)if(!deleted[v]&&deg[v]<=10)elig.push(v);
  let s0=state();
  if(elig.length){
   elig.sort((u,v)=>((deg[v]<=9&&agg(v)!==0n)?10:0)-((deg[u]<=9&&agg(u)!==0n)?10:0) || Number(agg(v)!==0n)-Number(agg(u)!==0n)||u-v);
   let u=elig[0],w=agg(u);if(deg[u]<=9&&w!==0n){records.push({greedy:u,current:deg[u],aggregate:String(w)});return terminal("active_slack")}
   records.push({greedy:u,current:deg[u],aggregate:String(w)});p[u]=-w;remove(u)
  }else{
   // test full layer links of deleted vertices; if none, local shortest-cycle
   // probes in current-degree11 graph. This is only a search on supplied controls.
   let C=null;
   outer:for(let v=0;v<n;v++)if(deleted[v])for(const layer of layers){
    let L=[...layer[v]];if(L.length<4||L.length%2||L.some(u=>deleted[u]||deg[u]!==11))continue;
    let S=new Set(L);if(L.some(u=>[...layer[u]].filter(w=>S.has(w)).length!==2))continue;
    let path=[L[0]],prev=-1,cur=L[0];for(let j=1;j<L.length;j++){let q=[...layer[cur]].find(w=>S.has(w)&&w!==prev);if(path.includes(q))break;path.push(q);prev=cur;cur=q}
    if(path.length!==L.length)continue;
    let e=0;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)if(g[L[i]].has(L[j]))e++;
    if(e<=L.length+1){C=path;break outer}
   }
   // Also direct induced even cycles via shortest alternate paths,
   // only on current-degree11 boundary graph in this fixed control.
   if(!C){const K=new Set(Array.from({length:n},(_,v)=>v).filter(v=>!deleted[v]&&deg[v]===11));
    outer2:for(const u of K)for(const v of g[u])if(K.has(v)&&u<v){
     let prev=new Map([[u,-1]]),Q=[u];for(let i=0;i<Q.length&&!prev.has(v);i++)for(const w of g[Q[i]])if(K.has(w)&&!(Q[i]===u&&w===v)&&!prev.has(w)){prev.set(w,Q[i]);Q.push(w)}
     if(!prev.has(v))continue;let P=[],w=v;while(w!==-1){P.push(w);w=prev.get(w)}if(P.length>=4&&P.length%2===0){C=P;break outer2}
    }
   }
   if(!C)return terminal("no_greedy_or_cycle");
   const r=batch(C);if(r==="annihilator_payment")return terminal(r);if(!r)return terminal("unsupported_cycle");
  }
  const s1=state();if(s0.boundary&&s1.boundary===0)annih++;
  if(deleted.every(x=>x))return terminal("whole_graph");
 }
 return terminal("round_limit")
}
function execute(fixtures){
 let out={};for(const [name,obj] of Object.entries(fixtures)){
  const layers=obj.layers_sparse6.map(sparse6),n=layers[0].length, g=layers[0].map((a,i)=>new Set([...a,...layers[1][i]]));let roots=Array.from({length:n},(_,v)=>v).filter(v=>g[v].size===11),R=roots.map(x=>trial(g,layers,x)),counts={};
  for(const r of R)counts[r.reason]=(counts[r.reason]||0)+1;
  out[name]={n,roots:roots.length,counts,withCycle:R.filter(r=>r.cycleSteps).length,withHigh:R.filter(r=>r.high).length,annihilationSum:R.reduce((s,r)=>s+r.annih,0),maxSteps:Math.max(...R.map(r=>r.steps)),results:R};
 }return out
}

if(typeof require!=="undefined"&&require.main===module){const fs=require("fs");let fixtures={};for(const p of process.argv.slice(2))Object.assign(fixtures,JSON.parse(fs.readFileSync(p,"utf8")));console.log(JSON.stringify(execute(fixtures),null,2));}
