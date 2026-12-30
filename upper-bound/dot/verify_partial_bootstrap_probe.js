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
function verify(fixtures,report){
 const out={};
 for(const [name,obj] of Object.entries(report)){
  const L=fixtures[name].layers_sparse6.map(decode),G=L[0].map((N,i)=>new Set([...N,...L[1][i]])),d=G.map(N=>N.size);
  if(G.length!==obj.n||d.filter(x=>x===11).length!==obj.roots)throw Error("fixture mismatch");
  let roots=new Set(),nz=0,cyc=0;
  for(const w of obj.results){
   if(w.reason!=="active_slack")throw Error("unexpected incomplete certificate");
   const A=[],batches=[],prev=new Set();
   for(let j=0;j<w.records.length;j++){
    const rec=w.records[j];
    if(j===0){if(rec.root!==w.root||d[rec.root]!==11||roots.has(rec.root))throw Error("root");roots.add(rec.root);batches.push({V:[rec.root],alpha:[0]});prev.add(rec.root);continue;}
    if(rec.greedy!==undefined){
     const v=rec.greedy,dnow=d[v]-[...G[v]].filter(u=>prev.has(u)).length;if(dnow!==rec.current||prev.has(v)||dnow>10)throw Error("greedy");if(j===w.records.length-1&&dnow>9)throw Error("no final surplus");prev.add(v);batches.push({V:[v],alpha:[0]});
    }else if(rec.cycle){
     const V=rec.cycle,n=V.length;if(n%2||n<4||V.some(v=>prev.has(v)||d[v]-[...G[v]].filter(u=>prev.has(u)).length!==11))throw Error("cycle degree");
     let g=V.map(u=>V.flatMap((v,i)=>G[u].has(v)?[i]:[]));for(let i=0;i<n;i++)if(!g[i].includes((i+1)%n))throw Error("cycle edge");
     let a=g.map(v=>v.length-1);if(rec.alpha>=0)a[rec.alpha]--;if(a.some(x=>x<0)||directCoeff(g,a)===0n)throw Error("cycle coefficient");
     V.forEach(v=>prev.add(v));batches.push({V,alpha:a});cyc++;
    }else throw Error("bad record");
   }
   const D=batches.flatMap(b=>b.V),m=D.length,idx=new Map(D.map((v,i)=>[v,i])),g=D.map(v=>[...G[v]].filter(u=>idx.has(u)).map(u=>idx.get(u)));
   const order=new Map(),alpha=[];batches.forEach((b,j)=>b.V.forEach((v,i)=>{order.set(v,j);alpha[idx.get(v)]=b.alpha[i]}));
   const target=D.map((v,i)=>alpha[i]+[...G[v]].filter(u=>order.has(u)&&order.get(u)>order.get(v)).length);
   target[0]--;target[m-1]++;
   if(target.some((x,i)=>x<0||x>=11-d[D[i]]+g[i].length))throw Error("bad target");
   if(target.reduce((s,x)=>s+x,0)!==g.reduce((s,x)=>s+x.length,0)/2)throw Error("degree sum");
   const coeff=directCoeff(g,target);if(!coeff)throw Error("zero final coefficient");
   nz++;
  }
  out[name]={roots:roots.size,nonzeroFinalCoefficients:nz,cycleBatches:cyc};
 }
 return out;
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("fs"),report=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));let fixtures={};for(const p of process.argv.slice(3))Object.assign(fixtures,JSON.parse(fs.readFileSync(p,"utf8")));console.log(JSON.stringify(verify(fixtures,report),null,2));}
