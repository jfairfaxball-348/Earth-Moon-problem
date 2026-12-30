// Independent weak-degeneracy certificate checker. Node.js, no dependencies.
// Usage: node verify_weak_deg10_controls.js gallai_bootstrap_controls.json bootstrap_P29_controls.json weak_deg10_controls_certificates.json
const fs=require("fs"),read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
function layer(input){
  let s=input.trim(); if(s[0]!==":")throw Error("sparse6");
  const c=Array.from(s.slice(1),ch=>ch.charCodeAt(0)-63);let p=0;
  function get(k){if(p+k>6*c.length)return null;let v=0;while(k--){v=2*v+((c[Math.floor(p/6)]>>(5-p%6))&1);p++}return v}
  let n=get(6);if(n===63){n=get(18);if(n===262143)throw Error("huge sparse6 not used")}
  let k=1;while(2**k<n)k++;
  let v=0,edges=[];while(p+1+k<=6*c.length){if(get(1))v++;let x=get(k);if(v>=n||x>=n)break;if(x>v)v=x;else if(x<v)edges.push([v,x]);else throw Error("loop")}
  return {n,edges};
}
function graph(layers){const a=layer(layers[0]),b=layer(layers[1]);if(a.n!==b.n)throw Error("order");const G=Array.from({length:a.n},()=>new Set);for(const [u,v] of [...a.edges,...b.edges]){G[u].add(v);G[v].add(u)}return G}
function verify(G,C){
 const n=G.length;if(C.order.length!==n)throw Error("length");const live=new Set(Array.from({length:n},(_,i)=>i)),f=Array(n).fill(10),L=Array(n).fill((1<<11)-1),color=Array(n).fill(-1);let saves=0,minBudget=10;
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 for(const [u,w] of C.order){
   if(!live.has(u)||f[u]<0)throw Error("remove");
   if(w!==-1&&(!live.has(w)||!G[u].has(w)||f[u]<=f[w]))throw Error("Save legality");
   if(w!==-1)saves++;
   if(pop(L[u])<f[u]+1)throw Error("list invariant");
   let m=L[u];if(w!==-1&&pop(L[w])===f[w]+1)m&=~L[w];
   if(!m)throw Error("no actual color");let bit=m&-m;color[u]=Math.log2(bit);
   live.delete(u);for(const v of G[u])if(live.has(v)){
      if(v!==w)f[v]--;if(f[v]<0)throw Error("negative budget");
      L[v]&=~bit;if(pop(L[v])<f[v]+1)throw Error("list invariant after");
      minBudget=Math.min(minBudget,f[v]);
   }
 }
 if(live.size!==0||saves!==C.save_count)throw Error("incomplete");
 for(let v=0;v<n;v++)for(let u of G[v])if(color[u]===color[v])throw Error("edge conflict");
 return {n,m:G.reduce((s,a)=>s+a.size,0)/2,maxDegree:Math.max(...G.map(a=>a.size)),saves,minBudget,colorsUsed:new Set(color).size,verified:true};
}
const controls={...read(process.argv[2]),...read(process.argv[3])},certs=read(process.argv[4]);const out={};for(const [name,C] of Object.entries(certs))out[name]=verify(graph(controls[name].layers_sparse6),C);console.log(JSON.stringify(out));
