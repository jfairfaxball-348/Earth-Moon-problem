// Numerical harmonic calibration and independently validated integer routing witnesses.
// node calibrate_exact_plateau_routing.js gallai_bootstrap_controls.json bootstrap_P29_controls.json
const fs=require('fs'),input={...JSON.parse(fs.readFileSync(process.argv[2])),...JSON.parse(fs.readFileSync(process.argv[3]))};
const run=()=>{function decode(s){let c=[...s.slice(1)].map(x=>x.charCodeAt(0)-63);let n=c[0]===63?(c[1]<<12)+(c[2]<<6)+c[3]:c[0], bits=c.slice(c[0]===63?4:1).map(x=>x.toString(2).padStart(6,"0")).join("");let k=Math.ceil(Math.log2(n)),v=0,edges=[];for(let i=0;i+k<bits.length;i+=k+1){let b=+bits[i],x=parseInt(bits.slice(i+1,i+k+1),2);if(b)v++;if(v>=n||x>=n)break;if(x>v)v=x;else if(x!==v)edges.push([x,v])}return {n,edges}}
function graph(ls){let [A,B]=ls.map(decode),G=Array.from({length:A.n},()=>new Set);for(let [a,b] of A.edges.concat(B.edges)){G[a].add(b);G[b].add(a)}return G.map(x=>[...x])}
function solve(G,max=10000){let n=G.length,c=Array(n).fill(1),it=0,error=Infinity;const load=(v,x)=>G[v].reduce((s,w)=>s+c[w]/(x+c[w]),0);
for(it=0;it<max;it++){
 let change=0;for(let v=0;v<n;v++){
  let prev=c[v],lo=1,hi=Math.max(2,prev*2);
  if(load(v,1)<=6)c[v]=1;
  else {while(load(v,hi)>6)hi*=2;for(let q=0;q<36;q++){let mid=(lo+hi)/2;if(load(v,mid)>6)lo=mid;else hi=mid}c[v]=(lo+hi)/2;}
  change=Math.max(change,Math.abs(c[v]-prev));
 }
 if(change<1e-10){error=Math.max(...c.map((v,i)=>v>1+1e-8?Math.abs(load(i,v)-6):Math.max(0,load(i,v)-6)));if(error<1e-7)break}
}
let M=G.map((_,i)=>i).filter(i=>c[i]<=1+1e-7),S=new Set(M),roots=G.map((_,i)=>i).filter(i=>G[i].length===11),high=G.map((_,i)=>i).filter(i=>G[i].length>=13),m12=M.filter(i=>G[i].length===12);
let bad=m12.filter(v=>G[v].some(w=>!S.has(w)));
return {it,error,n,plateau:M.length,plateauRoots:roots.filter(v=>S.has(v)).length,plateauD12:m12.length,plateauD12Outside:bad.length,high:high.length,roots:roots.length,excess:high.reduce((s,v)=>s+G[v].length-12,0),maxWeight:Math.max(...c),minNonplateau:Math.min(...c.filter(x=>x>1+1e-7)),c};
}

function pathRouting(G,c,target){
 const n=G.length,S=n,T=n+1,SS=n+2,TT=n+3,NN=n+4,A=Array.from({length:NN},()=>[]),bal=Array(NN).fill(0),R=[];
 function edge(u,v,cap){let k=A[u].length,j=A[v].length;A[u].push({v,cap,rev:j,orig:cap});A[v].push({v:u,cap:0,rev:k,orig:0});return A[u][k]}
 function arc(u,v,l,h,kind){let e=edge(u,v,h-l);bal[u]-=l;bal[v]+=l;let row={u,v,l,h,e,kind};R.push(row);return row}
 const roots=G.flatMap((ns,i)=>ns.length===11?[i]:[]),highs=G.flatMap((ns,i)=>ns.length>=13?[i]:[]),Q=highs.reduce((s,h)=>s+G[h].length-12,0)+1;
 for(let v of roots)arc(S,v,c[v]>1+1e-7?1:0,1,'root');
 for(let h of highs){let d=G[h].length-12+(h===target?1:0);arc(h,T,d,d,'high')}
 for(let v=0;v<n;v++)for(let w of G[v])if(c[w]>=c[v]-1e-7)arc(v,w,0,1,'graph');
 arc(T,S,Q,Q,'return');
 let need=0;for(let v=0;v<n+2;v++)if(bal[v]>0){edge(SS,v,bal[v]);need+=bal[v]}else if(bal[v]<0)edge(v,TT,-bal[v]);
 function flow(){let tot=0;
  while(true){let prev=Array(NN).fill(null),q=[SS];prev[SS]=[-1,-1];
   for(let i=0;i<q.length&&!prev[TT];i++)for(let j=0;j<A[q[i]].length;j++){let e=A[q[i]][j];if(e.cap>0&&!prev[e.v]){prev[e.v]=[q[i],j];q.push(e.v)}}
   if(!prev[TT])break;let v=TT,d=Infinity;while(v!==SS){let [u,j]=prev[v];d=Math.min(d,A[u][j].cap);v=u}v=TT;while(v!==SS){let [u,j]=prev[v],e=A[u][j];e.cap-=d;A[v][e.rev].cap+=d;v=u}tot+=d;
  }return tot
 }
 if(flow()!==need)return null;
 for(let r of R)r.f=r.l+r.e.orig-r.e.cap;
 let g=Array.from({length:n},()=>new Map),end=new Map,used=[];
 for(let r of R)if(r.f>0&&r.kind==='graph')g[r.u].set(r.v,r.f);else if(r.f>0&&r.kind==='high')end.set(r.u,r.f);else if(r.f>0&&r.kind==='root')used.push(r.v);
 for(let u=0;u<n;u++)for(let [v,z] of g[u])if(z>0&&g[v].get(u)>0){let d=Math.min(z,g[v].get(u));g[u].set(v,z-d);g[v].set(u,g[v].get(u)-d)}
 let paths=[];
 for(let r of used){const seen=new Set([r]);function dfs(v){if((end.get(v)||0)>0){end.set(v,end.get(v)-1);return [v]}for(let [w,z] of g[v])if(z>0&&!seen.has(w)){seen.add(w);let p=dfs(w);if(p){g[v].set(w,z-1);return [v,...p]}}return null}
 let p=dfs(r);if(!p)throw Error('decomp');paths.push(p)}
 let ue=new Set,rs=new Set,counts=new Map;
 for(let p of paths){if(rs.has(p[0])||G[p[0]].length!==11||G[p.at(-1)].length<13)throw Error('endpoints');rs.add(p[0]);for(let i=1;i<p.length;i++){let a=p[i-1],b=p[i],key=[Math.min(a,b),Math.max(a,b)].join(',');if(ue.has(key)||!G[a].includes(b)||c[b]<c[a]-1e-7)throw Error('edge');ue.add(key)}counts.set(p.at(-1),(counts.get(p.at(-1))||0)+1)}
 for(let h of highs)if(counts.get(h)!==G[h].length-12+(h===target?1:0))throw Error('sink demand');
 for(let r of roots)if(c[r]>1+1e-7&&!rs.has(r))throw Error('lower source');
 return {target,paths,unused:roots.filter(r=>!rs.has(r)),edgeCount:ue.size};
}
const out={};for(let [name,x] of Object.entries(input)){
 const G=graph(x.layers_sparse6),s=solve(G);let M=new Set(s.c.flatMap((v,i)=>v<=1+1e-7?[i]:[])),minEdges=0;for(let v of M)for(let w of G[v])if(w>v&&M.has(w))minEdges++;
 const high=G.flatMap((ns,i)=>ns.length>=13?[i]:[]),routings=high.map(h=>pathRouting(G,s.c,h)).filter(Boolean);
 out[name]={...s,minEdges,routes:routings};console.log({name,n:s.n,plateau:s.plateau,minEdges,high:s.high,extraRoutable:routings.length,example:routings[0]&&{target:routings[0].target,paths:routings[0].paths.length,unused:routings[0].unused.length,edges:routings[0].edgeCount}});
}return out;}; const output=run(); if(process.argv[4])fs.writeFileSync(process.argv[4],JSON.stringify(output,null,2)+'\n');
