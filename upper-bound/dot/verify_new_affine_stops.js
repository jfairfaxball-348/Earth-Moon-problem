// Independent replay of earlier actual-list stopping prefixes on fixed controls.
// Computes all profile coefficients directly on final region graph, not by transfer recursion.
// Independent certificate replay: final graph polynomial coefficient via vertex elimination.
// Run: node verify_partial_bootstrap_probe.js partial_bootstrap_probe_results.json bootstrap_P29_controls.json gallai_bootstrap_controls.json
"use strict";
function decode(s){
 const z=[...s.slice(1)].map(c=>c.charCodeAt(0)-63);let n=z[0],off=1;
 if(n===63){n=(z[1]<<12)+(z[2]<<6)+z[3];off=4}
 let k=Math.ceil(Math.log2(n)),v=0,buf=[],g=Array.from({length:n},()=>new Set());
 for(let i=off;i<z.length;i++)for(let j=5;j>=0;j--)buf.push((z[i]>>j)&1);
 for(let pos=0;pos+k<buf.length;){if(buf[pos++])v++;let u=0;for(let j=0;j<k;j++)u=2*u+buf[pos++];if(u>=n||v>=n)break;if(u>v)v=u;else if(u!==v){g[u].add(v);g[v].add(u)}}
 return g;
}
function directCoeff(g,target){
 // Local monomial coefficient of product over edges (X_u-X_v), u<v.
 // Recursive eliminate vertex, enforce number of selected incident factors.
 const n=g.length,pending=new Set(Array.from({length:n},(_,i)=>i)),r=target.slice(),memo=new Map();
 function solve(){
  if(!pending.size)return 1n;
  let v=-1,A=[];
  for(const x of pending){const w=g[x].filter(y=>pending.has(y));if(r[x]<0||r[x]>w.length)return 0n;if(v<0||w.length<A.length){v=x;A=w}}
  const key=[...pending].sort((a,b)=>a-b).map(i=>i+":"+r[i]).join(",");
  if(memo.has(key))return memo.get(key);
  pending.delete(v);let total=0n;
  function pick(i,k,sign){
   if(k<0||k>A.length-i)return;
   if(i===A.length){if(k===0)total+=sign*solve();return}
   const u=A[i];
   pick(i+1,k-1,v<u?sign:-sign);
   if(r[u]>0){r[u]--;pick(i+1,k,u<v?sign:-sign);r[u]++}
  }
  pick(0,r[v],1n);pending.add(v);memo.set(key,total);return total;
 }
 return solve();
}

function verifyNew(fixtures,report){let out={};for(let[name,R]of Object.entries(report)){
 let layers=fixtures[name].layers_sparse6.map(decode),G=layers[0].map((x,i)=>new Set([...x,...layers[1][i]])),d=G.map(x=>x.size),counts={},n=G.length,roots=new Set;
 for(let z of R.winners){
  if(roots.has(z.root)||d[z.root]!==11)throw Error("root");roots.add(z.root);
  let batches=[],seen=new Set;
  for(let i=0;i<z.priorRecords.length;i++){
   let r=z.priorRecords[i];
   if(i===0){if(r.root!==z.root)throw Error("root record");batches.push({V:[r.root],alpha:[0]});seen.add(r.root);continue}
   let V=r.greedy!==undefined?[r.greedy]:r.cycle;
   if(!V||V.some(v=>seen.has(v)))throw Error("record");
   let local=V.map(u=>V.flatMap((v,j)=>G[u].has(v)?[j]:[])),alpha=r.greedy!==undefined?[0]:local.map(a=>a.length-1);
   if(r.alpha>=0)alpha[r.alpha]--;
   if(alpha.some((a,j)=>a<0||a>=11-d[V[j]]+[...G[V[j]]].filter(v=>seen.has(v)).length+local[j].length)||directCoeff(local,alpha)===0n)throw Error("illegal batch");
   for(let v of V)seen.add(v);batches.push({V,alpha})
  }
  let D=batches.flatMap(x=>x.V),m=D.length;if(m!==z.prefix)throw Error("prefix");
  let idx=new Map(D.map((v,j)=>[v,j])),local=D.map(v=>[...G[v]].filter(w=>idx.has(w)).map(w=>idx.get(w))),order=new Map,alpha=[];
  batches.forEach((b,k)=>b.V.forEach((v,j)=>{order.set(v,k);alpha[idx.get(v)]=b.alpha[j]}));
  let base=D.map((v,i)=>alpha[i]+[...G[v]].filter(w=>order.has(w)&&order.get(w)>order.get(v)).length);base[0]--;
  // The root-alone exponent -1 is allowed as a base; shift at the root restores0.
  let p=D.map((v,i)=>{let a=base.slice();a[i]++;return directCoeff(local,a)}); // handles negative exponent via directCoeff
  const agg=u=>[...G[u]].filter(v=>idx.has(v)).reduce((s,v)=>s+p[idx.get(v)],0n),deg=u=>d[u]-[...G[u]].filter(v=>idx.has(v)).length;
  let B=z.vertices,S=new Set(B);if(B.length!==S.size||B.some(v=>idx.has(v)))throw Error("B");
  let e=0,t=0;for(let u of B)for(let v of G[u])if(S.has(v)&&u<v){e++;for(let w of G[v])if(S.has(w)&&v<w&&G[u].has(w))t++}
  if(e!==z.e)throw Error("edge count");
  if(z.kind==="rainbow_port"){
   if(!idx.has(z.port)||!p[idx.get(z.port)]||B.some(u=>!G[z.port].has(u)))throw Error("inactive port");
   let f=11-deg(z.port),delta=B.reduce((s,u)=>s+Math.max(0,deg(u)-11),0),omega=2;
   for(let mask=1;mask<1<<B.length;mask++){let P=B.filter((_,i)=>mask>>i&1);if(P.length>omega&&P.every((u,i)=>P.slice(i+1).every(v=>G[u].has(v))))omega=P.length}
   if(f!==z.f||delta!==z.delta||t!==z.triangles||omega!==z.omega||2*(e-B.length-delta)-omega*f-3*t<=0)throw Error("rainbow margin");
  }else{
   let W=B.map(agg);if(!W[0]||W.some(x=>x!==W[0])||B.some(u=>deg(u)>11))throw Error("uniform contact");
   if(z.kind==="uniform_bicycle"){
    let Q=[B[0]],C=new Map([[B[0],0]]);for(let i=0;i<Q.length;i++)for(let v of G[Q[i]])if(S.has(v)){if(!C.has(v)){C.set(v,1-C.get(Q[i]));Q.push(v)}else if(C.get(v)===C.get(Q[i]))throw Error("not bipartite")}
    if(Q.length!==B.length||e<=B.length)throw Error("bicycle");
   }else if(z.kind==="uniform_frozen_density"){if(t||2*e<=3*B.length)throw Error("density")}
   else throw Error("unknown kind");
  }
  counts[z.kind]=(counts[z.kind]||0)+1;
 }
 out[name]={verified:roots.size,counts};
 }return out;
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("fs"),[rp,...files]=process.argv.slice(2);let fixtures={};for(let p of files)Object.assign(fixtures,JSON.parse(fs.readFileSync(p,"utf8")));console.log(JSON.stringify(verifyNew(fixtures,JSON.parse(fs.readFileSync(rp,"utf8"))),null,2))}
