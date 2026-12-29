/* Exact arbitrary-size two-source DAG flow coefficient search.
 * Node 18. Graph-order independence: cap is optional exploratory prefix limit;
 * every emitted nonzero coefficient is a valid list-extension certificate.
 * Usage: node two_source_flow.js gallai_bootstrap_controls.json tbA
 */
const fs=require("fs");
const API=(()=>{
function decode(s){let c=[...s.slice(1)].map(x=>x.charCodeAt(0)-63);let n=c[0]===63?(c[1]<<12)+(c[2]<<6)+c[3]:c[0], bits=c.slice(c[0]===63?4:1).map(x=>x.toString(2).padStart(6,"0")).join("");let k=Math.ceil(Math.log2(n)),v=0,edges=[];for(let i=0;i+k<bits.length;i+=k+1){let b=+bits[i],x=parseInt(bits.slice(i+1,i+k+1),2);if(b)v++;if(v>=n||x>=n)break;if(x>v)v=x;else if(x!==v)edges.push([x,v])}return {n,edges}}
function loadLayers(s){let [A,B]=s.trim().split(/\r?\n/).map(decode);let G=Array.from({length:A.n},()=>new Set);for(let [u,v] of [...A.edges,...B.edges]){G[u].add(v);G[v].add(u)}return G}
function orderFrom(G,x,y,mode=0,seed=1){let D=[x,y],seen=new Set(D),counts=G.map(ns=>[...ns].filter(u=>seen.has(u)).length);let rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};while(true){let q=[];for(let v=0;v<G.length;v++)if(!seen.has(v)&&G[v].size-counts[v]<=10)q.push(v);if(!q.length)break;if(mode===1)q.sort((a,b)=>(G[a].size-counts[a])-(G[b].size-counts[b])||a-b);else if(mode===2)q.sort((a,b)=>counts[b]-counts[a]||a-b);let v=mode>=3?q[Math.floor(rng()*q.length)]:q[0];D.push(v);seen.add(v);for(let u of G[v])counts[u]++}return D}
function flowCoeff(G,D,supply){let n=D.length,ix=new Map(D.map((v,i)=>[v,i])),out=D.map((v,i)=>[...G[v]].map(w=>ix.get(w)).filter(j=>j!==undefined&&j>i).sort((a,b)=>a-b));let slack=D.map((v,i)=>10-G[v].size+[...G[v]].filter(w=>ix.has(w)&&ix.get(w)<i).length);
let total=supply.reduce((a,b)=>a+b,0);let map=new Map([["|",1n]]);let maxStates=1;function parse(s){return s?s.split(",").map(Number):[]}
for(let i=0;i<n;i++){let next=new Map;for(let [key,val] of map){if(val===0n)continue;let [a,b]=key.split("|"),p=parse(a),done=parse(b),inc=p.filter(j=>j===i).length,rest=p.filter(j=>j!==i),avail=inc+(supply[i]||0);
for(let take=0;take<=Math.min(avail,Math.max(0,slack[i]),total-done.length);take++){let emit=avail-take;if(emit>out[i].length||emit>2)continue;let fin=done.concat(Array(take).fill(i));function add(xs){let pp=rest.concat(xs).sort((a,b)=>a-b),k=pp.join(",")+"|"+fin.join(",");let z=(next.get(k)||0n)+(emit%2?-val:val);if(z===0n)next.delete(k);else next.set(k,z)}
if(emit===0)add([]);else if(emit===1){for(let j of out[i])add([j])}else for(let a=0;a<out[i].length;a++)for(let b=a+1;b<out[i].length;b++)add([out[i][a],out[i][b]])}}
map=next;if(map.size>maxStates)maxStates=map.size;if(!map.size)break}
let wins=[];for(let [key,val] of map){let [a,b]=key.split("|"),sinks=parse(b);if(!a&&sinks.length===total&&val!==0n)wins.push({sinks:sinks.map(i=>D[i]),coefficient:val.toString()})}return {wins,maxStates,slack}}
function find(G,x,y,mode=0,seed=1,cap=60){let D=orderFrom(G,x,y,mode,seed);let b=[1,Math.max(0,G[y].size-11)];let s=b.reduce((a,b)=>a+b,0);for(let n=3;n<=Math.min(cap,D.length);n++){let C=D.slice(0,n),ix=new Map(C.map((v,i)=>[v,i]));let slack=C.reduce((t,v,i)=>t+Math.max(0,10-G[v].size+[...G[v]].filter(w=>ix.has(w)&&ix.get(w)<i).length),0);if(slack<s)continue;let z=flowCoeff(G,C,b);if(z.wins.length)return {x,y,mode,seed,D:C,...z}}return {x,y,mode,seed,Dlen:D.length,no:true}}
return {loadLayers,orderFrom,flowCoeff,find};})();
module.exports=API;
if(require.main===module){
 const input=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
 const name=process.argv[3]||"tbA",G=API.loadLayers(input[name].layers_sparse6.join("\n"));
 const cap=process.argv[4]?Number(process.argv[4]):G.length;
 let certs=[],no=[];
 for(let x=0;x<G.length;x++)if(G[x].size===11)for(let y of G[x])if(G[y].size<=12){
   let w;for(let mode=0;mode<8;mode++){let z=API.find(G,x,y,mode,mode+1,cap);if(!z.no){w=z;break}}
   if(w)certs.push({x,y,D:w.D,sinks:w.wins[0].sinks,coefficient:w.wins[0].coefficient,mode:w.mode});else no.push([x,y])
 }
 console.log(JSON.stringify({certs,no}));
}
