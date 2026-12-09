"use strict";
// Agent 3: exact rainbow locks and bounded omission search. No dependencies.
function library(){
"use strict";
const assert=(x,m="assertion failed")=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
function graph(n,E){
 assert(Number.isInteger(n)&&n>=1&&n<=16,"supported patch size 1..16");
 const g=range(n).map(()=>Array(n).fill(false));
 for(const [u,v] of E){assert(Number.isInteger(u)&&Number.isInteger(v)&&u>=0&&v>=0&&u<n&&v<n&&u!==v&&!g[u][v],"bad edge");g[u][v]=g[v][u]=true}
 return g;
}
function lock(g,L){
 const n=g.length;assert(L.length===n&&L.every((a,u)=>a.includes(u)&&new Set(a).size===a.length&&a.every(c=>Number.isInteger(c)&&c>=0&&c<n)),"reference identity must be allowed");
 const a=L.map(row=>range(n).map(c=>row.includes(c)));
 const reach=a.map(row=>row.slice());
 for(let z=0;z<n;z++)for(let u=0;u<n;u++)if(reach[u][z])for(let w=0;w<n;w++)reach[u][w] ||= reach[z][w];
 for(let w=0;w<n;w++)for(let z=0;z<n;z++)if(a[z][w]&&reach[w][z])for(let u=0;u<n;u++)if(u!==z&&a[u][w]&&!g[u][z]){
   // Rotate along an actual directed cycle, then copy at the nonadjacent recipient.
   const p=range(n),path=[w],seen=new Set([w]),parent=Array(n).fill(-1);
   if(z!==w){for(const x of path){if(x===z)break;for(let y=0;y<n;y++)if(a[x][y]&&!seen.has(y)){seen.add(y);path.push(y);parent[y]=x}}assert(seen.has(z));let y=z;while(y!==w){const x=parent[y];p[x]=y;y=x}p[z]=w}
   p[u]=w;
   assert(p.every((c,x)=>a[x][c])&&g.every((row,x)=>row.every((e,y)=>!e||p[x]!==p[y]))&&new Set(p).size<n,"invalid recolouring witness");
   return {locked:false,color:w,recipient:z,copier:u,colouring:p};
 }
 return {locked:true};
}
function direct(g,L){
 const n=g.length,p=Array(n).fill(-1);let witness=null;
 function dfs(u){if(u===n){if(new Set(p).size<n){witness=p.slice();return true}return false}
   for(const c of L[u])if(range(u).every(v=>!g[u][v]||p[v]!==c)){p[u]=c;if(dfs(u+1))return true}p[u]=-1;return false}
 dfs(0);return witness;
}
function classify(input,budget=1000000){
 const {n,edges,omission_budget:b}=input,g=graph(n,edges),N=g.map(row=>range(n).filter(v=>row[v]));assert(b.length===n&&b.every(x=>Number.isInteger(x)&&x>=0),"bad omission budget");
 const options=N.map((ns,u)=>{const k=Math.min(ns.length,b[u]),out=[];function rec(i,left,mask){if(!left){out.push(mask);return}for(let j=i;j<=ns.length-left;j++)rec(j+1,left-1,mask|(1<<ns[j]))}rec(0,k,0);return out});
 const order=range(n).sort((u,v)=>options[u].length-options[v].length||N[v].length-N[u].length),omit=Array(n).fill(null);
 const triples=[];
 for(let w=0;w<n;w++)for(let i=0;i<N[w].length;i++)for(let j=i+1;j<N[w].length;j++){const u=N[w][i],z=N[w][j];if(!g[u][z])triples.push([u,w,z])}
 let nodes=0,complete=0,pruned=0,stop=false,answer=null;
 function necessary(){
   for(const [u,w,z] of triples)if(omit[u]!==null&&omit[w]!==null&&omit[z]!==null&&!(omit[u]&(1<<w))&&!(omit[z]&(1<<w))&&(!(omit[w]&(1<<u))||!(omit[w]&(1<<z))))return false;
   return true;
 }
 function rec(i){if(stop||answer)return;if(nodes>=budget){stop=true;return}nodes++;
   if(i===n){complete++;const L=N.map((ns,u)=>[u,...ns.filter(v=>!(omit[u]&(1<<v)))]);if(lock(g,L).locked)answer=L;return}
   const u=order[i];for(const m of options[u]){omit[u]=m;if(necessary())rec(i+1);else pruned++;if(stop||answer)break}omit[u]=null;
 }
 rec(0);return answer?{status:"ABSTRACT_RAINBOW_LOCK",lists:answer,nodes,complete,pruned}:stop?{status:"UNKNOWN",nodes,complete,pruned}:{status:"REDUCIBLE_FROM_G_MINUS_V",nodes,complete,pruned};
}
function test(){
 let profiles=0,locked=0,recoloured=0,randomProfiles=0;
 for(let n=1;n<=4;n++){
  const E=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)E.push([i,j]);
  const arcs=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)arcs.push([i,j]);
  for(let m=0;m<(1<<E.length);m++){const g=graph(n,E.filter((e,i)=>m&(1<<i)));
   for(let a=0;a<(1<<arcs.length);a++){const L=range(n).map(i=>[i]);arcs.forEach(([u,v],i)=>{if(a&(1<<i))L[u].push(v)});const z=lock(g,L),brute=direct(g,L);assert(z.locked===!brute,"exhaustive disagreement");profiles++;if(z.locked)locked++;else recoloured++}
  }
 }
 let seed=0x35151;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>8)%n}
 for(let i=0;i<5000;i++){const n=5+rnd(3),E=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(rnd(2))E.push([u,v]);const g=graph(n,E),L=g.map((row,u)=>[u,...range(n).filter(v=>v!==u&&rnd(3)===0&&(i%2===0||row[v]))]);assert(lock(g,L).locked===!direct(g,L),"random disagreement");randomProfiles++}
 const cycle=(n,o=0)=>range(n).map(i=>[o+i,o+(i+1)%n]),path=(n,o=0)=>range(n-1).map(i=>[o+i,o+i+1]);
 const cases=[
  {name:"K2_3_no_excess",n:5,edges:[0,1].flatMap(u=>[2,3,4].map(v=>[u,v])),omission_budget:Array(5).fill(1)},
  {name:"K2_3_one_excess",n:5,edges:[0,1].flatMap(u=>[2,3,4].map(v=>[u,v])),omission_budget:[1,1,1,1,2]},
  {name:"wheel5",n:6,edges:cycle(5).concat(range(5).map(v=>[v,5])),omission_budget:Array(6).fill(1)},
  {name:"wheel6",n:7,edges:cycle(6).concat(range(6).map(v=>[v,6])),omission_budget:Array(7).fill(1)},
  {name:"full_5_6",n:11,edges:cycle(5).concat(cycle(6,5)),omission_budget:Array(11).fill(1)},
  {name:"near_wheel_join",n:11,edges:cycle(5).concat(path(6,5),[[0,5]]),omission_budget:Array(11).fill(1)},
  {name:"full_5_6_one_low_neighbour",n:11,edges:cycle(5).concat(cycle(6,5)),omission_budget:[0,...Array(10).fill(1)]},
  {name:"full_5_6_one_cross_edge",n:11,edges:cycle(5).concat(cycle(6,5),[[0,5]]),omission_budget:Array(11).fill(1)}
 ];
 const named=cases.map(x=>({input:x,...classify(x)}));assert(named[0].status==="REDUCIBLE_FROM_G_MINUS_V"&&named[1].status==="ABSTRACT_RAINBOW_LOCK"&&named[2].status==="REDUCIBLE_FROM_G_MINUS_V"&&named[3].status==="REDUCIBLE_FROM_G_MINUS_V"&&named[4].status==="ABSTRACT_RAINBOW_LOCK"&&named[5].status==="ABSTRACT_RAINBOW_LOCK"&&named[6].status==="REDUCIBLE_FROM_G_MINUS_V"&&named[7].status==="REDUCIBLE_FROM_G_MINUS_V","named result mismatch");
 return {profiles,locked,recoloured,randomProfiles,named};
}
function scan(d,budget=1000000){
 const n=d.num_vertices||d.n,g=range(n).map(()=>new Set());for(const [u,v] of d.edges||d.edges_part1.concat(d.edges_part2)){g[u].add(v);g[v].add(u)}
 const records=[];
 for(let v=0;v<n;v++)if(g[v].size===11){const V=[...g[v]].sort((a,b)=>a-b),edges=[];for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)if(g[V[i]].has(V[j]))edges.push([i,j]);const input={n:11,edges,omission_budget:V.map(u=>g[u].size-11)};assert(input.omission_budget.every(x=>x>=0));records.push({v,V,input,...classify(input,budget)})}
 return {summary:Object.fromEntries(["REDUCIBLE_FROM_G_MINUS_V","ABSTRACT_RAINBOW_LOCK","UNKNOWN"].map(s=>[s,records.filter(r=>r.status===s).length])),records};
}
return {lock,graph,direct,classify,test,scan};
}
const api=library();module.exports=api;
if(require.main===module){const fs=require("fs"),a=process.argv.slice(2);console.log(JSON.stringify(a[0]==="--classify"?api.classify(JSON.parse(fs.readFileSync(a[1],"utf8")),a[2]?Number(a[2]):1000000):a[0]==="--scan"?api.scan(JSON.parse(fs.readFileSync(a[1],"utf8")),a[2]?Number(a[2]):1000000):api.test(),null,2))}
