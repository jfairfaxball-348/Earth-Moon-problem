// Node 18+, input tbA_layers.s6 from public rStation post 74.
const fs=require("fs");
function decode(s){let c=[...s.slice(1)].map(x=>x.charCodeAt(0)-63);let n=(c[1]<<12)+(c[2]<<6)+c[3];let bits=c.slice(4).map(x=>x.toString(2).padStart(6,"0")).join("");let k=Math.ceil(Math.log2(n)),v=0,edges=[];for(let i=0;i+k<bits.length;i+=k+1){let b=+bits[i],x=parseInt(bits.slice(i+1,i+k+1),2);if(b)v++;if(v>=n||x>=n)break;if(x>v)v=x;else if(x!==v)edges.push([x,v])}return {n,edges}}
let [A,B]=fs.readFileSync(process.argv[2]||"tbA_layers.s6","utf8").trim().split(/\r?\n/).map(decode),n=A.n;
function adj(edges){let d=Array.from({length:n},()=>new Set);for(let [i,j]of edges){d[i].add(j);d[j].add(i)}return d}
let L=[adj(A.edges),adj(B.edges)],G=adj([...A.edges,...B.edges]),deg=G.map(x=>x.size),low=deg.map((d,i)=>d===11?i:-1).filter(i=>i>=0);
function closure(x,a,b){let good=new Set;for(let i=0;i<n;i++)if(i!==a&&i!==b&&(deg[i]===11||(deg[i]===12&&G[i].has(a)&&G[i].has(b))))good.add(i);let S=new Set([x]),q=[x];for(let j=0;j<q.length;j++)for(let v of G[q[j]])if(good.has(v)&&!S.has(v)){S.add(v);q.push(v)}return S}
function reachable(T,S,a,b){let seen=new Set([a]),q=[a];for(let i=0;i<q.length;i++)for(let z of T[q[i]]){if(z===b)return true;if(S.has(z)&&!seen.has(z)){seen.add(z);q.push(z)}}return false}
let stats={n,edges:A.edges.length+B.edges.length,unionDegreeSum:deg.reduce((s,x)=>s+x,0),degreeCounts:deg.reduce((m,d)=>(m[d]=(m[d]||0)+1,m),{}),low:low.length,edgePairs:0,edgeS:{},edgePath:0,rootPairs:0,rootS:{},rootPath:0,noNonadjCommon:0};
for(let x of low){for(let y of G[x]){if(deg[y]>12)continue;let c=[...G[x]].filter(z=>G[y].has(z)),any=false;for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++){let a=c[i],b=c[j];if(G[a].has(b))continue;any=true;stats.edgePairs++;let S=closure(x,a,b);if(!S.has(y))throw Error("missing mate");stats.edgeS[S.size]=(stats.edgeS[S.size]||0)+1;if(L.every(T=>reachable(T,S,a,b)))stats.edgePath++}if(!any)stats.noNonadjCommon++}
let c=[...G[x]];for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++){let a=c[i],b=c[j];if(G[a].has(b))continue;stats.rootPairs++;let S=closure(x,a,b);stats.rootS[S.size]=(stats.rootS[S.size]||0)+1;if(L.every(T=>reachable(T,S,a,b)))stats.rootPath++}}
console.log(JSON.stringify(stats));
