"use strict";
// Agent 3: necessary closed-star exterior conditions. No dependencies.
function library(){
"use strict";
const assert=(x,m="assertion failed")=>{if(!x)throw Error(m)};
const range=n=>Array.from({length:n},(_,i)=>i);
const key=a=>a.slice().sort((a,b)=>a-b).join(",");
const edgeKey=e=>key(e);
const cycle=(n,o=0)=>range(n).map(i=>[o+i,o+(i+1)%n]);
function graph(n,E){const G=range(n).map(()=>new Set());for(const [u,v] of E){assert(u!==v&&G[u]&&G[v]&&!G[u].has(v),"bad edge");G[u].add(v);G[v].add(u)}return G}
function comps(G,V){const R=new Set(V),out=[];while(R.size){const u=R.values().next().value,q=[u];R.delete(u);for(const v of q)for(const w of G[v])if(R.delete(w))q.push(w);out.push(q)}return out}
function footprint(C,CE,marks){
 if(new Set(marks.map(S=>S.length)).size>1)return {possible:false,reason:"different weights"};
 if(new Set(marks.map(key)).size===1)return {possible:true,reason:"identical marks"};
 const t=marks[0].length,U=[...new Set(marks.flat())],E=new Set(CE.map(edgeKey)),rest=C.filter(v=>!U.includes(v));let answer=null;
 if(U.length>t+2)return {possible:false,reason:"union too large"};
 function rec(i,left,A){if(answer)return;if(!left){const R=U.concat(A),supports=marks.map(S=>R.filter(v=>!S.includes(v)));if(supports.every(S=>S.length===2&&E.has(key(S)))&&R.every(v=>supports.filter(S=>S.includes(v)).length<=2))answer={R,supports};return}for(let j=i;j<=rest.length-left;j++)rec(j+1,left-1,A.concat(rest[j]))}
 rec(0,t+2-U.length,[]);return answer?{possible:true,...answer}:{possible:false,reason:"no common support footprint"};
}
function scan(input){
 const n=input.n||input.num_vertices,G=graph(n,input.edges||input.edges_part1.concat(input.edges_part2)),L=range(n).filter(v=>G[v].size===11),clean=[],violations=[],records=[];
 for(const v of L){const C=[...G[v]],S=new Set(C),CE=C.flatMap(u=>[...G[u]].filter(w=>S.has(w)&&u<w).map(w=>[u,w]));
  if(C.some(u=>G[u].size>12||[...G[u]].filter(w=>S.has(w)).length<2)||CE.some(([u,w])=>C.some(z=>G[u].has(z)&&G[w].has(z))))continue;
  clean.push(v);const start=violations.length,report=(type,extra)=>violations.push({v,type,...extra});
  if(C.some(u=>G[u].size!==12||[...G[u]].filter(w=>S.has(w)).length!==2)){report("old clean cycle restriction",{});continue}
  const CC=comps(G,C),four=CC.some(K=>K.length===4),B=[...new Set(C.flatMap(u=>[...G[u]].filter(z=>z!==v&&!S.has(z))))],T=new Map(B.map(z=>[z,[...G[z]].filter(u=>S.has(u))]));
  for(const z of B)if(G[z].size-T.get(z).length<10)report("boundary degree below ten",{z,contacts:T.get(z),degree:G[z].size});
  const sat=B.filter(z=>G[z].size-T.get(z).length===10);
  for(const K of comps(G,sat)){
   if(K.some(z=>K.some(w=>z!==w&&!G[z].has(w)))){report("saturated component not clique",{K});continue}
   if(new Set(K.map(z=>T.get(z).length)).size>1){report("saturated edge unequal weights",{K});continue}
   if(!four){const f=footprint(C,CE,K.map(z=>T.get(z)));if(!f.possible)report("saturated clique footprint",{K,marks:K.map(z=>T.get(z)),detail:f})}
  }
  for(const w of L)if(w!==v){const common=[...G[w]].filter(u=>S.has(u));if(common.length>=2)report("two low stars overlap",{w,common})}
  records.push({v,cycles:CC.map(K=>K.length),boundary:B.length,saturated:sat.length,violations:violations.length-start});
 }
 const A=new Set(clean);for(let h=0;h<n;h++){const V=[...G[h]].filter(v=>A.has(v));if(V.length>=3)violations.push({type:"three clean centers",h,centers:V})}
 if(input.edges_part1&&input.edges_part2&&input.rotations){
  const P=[graph(n,input.edges_part1),graph(n,input.edges_part2)];
  for(let i=0;i<2;i++)for(let h=0;h<n;h++){
   const R=input.rotations[i][h];if(!R||R.length<3||R.length!==P[i][h].size||new Set(R).size!==R.length||!R.every((u,j)=>P[i][h].has(u)&&P[i][u].has(R[(j+1)%R.length])))continue;
   const V=R.filter(v=>A.has(v));if(V.length>=2&&R.length<8)violations.push({type:"same-page clean centers short link",h,page:i,degree:R.length,centers:V});
   if(R.length<=5)for(const v of V){if(comps(G,[...G[v]]).some(K=>K.length===4))continue;if(!R.some(z=>z!==v&&!G[v].has(z)&&G[z].size>=13))violations.push({type:"short spoke without excess",v,h,page:i,degree:R.length})}
  }
 }
 return {n,low_count:L.length,clean_count:clean.length,records,violations};
}
function test(){
 let supportProfiles=0,alternativeMatchings=0;
 const signature=(a,b)=>[key(a),key(b)].sort().join(";");
 for(const lengths of [[11],[5,6],[4,7],[4],[5],[6],[7],[8],[4,4]]){
  let o=0,CE=[];for(const l of lengths){CE=CE.concat(cycle(l,o));o+=l}
  for(const a of CE)for(const b of CE){supportProfiles++;for(const c of CE)for(const d of CE)if(key(a.concat(b))===key(c.concat(d))&&signature(a,b)!==signature(c,d)){assert(lengths.includes(4)&&new Set(a.concat(b)).size===4,"unaccounted alternate matching");alternativeMatchings++}}
 }
 const C=range(11),CE=cycle(5).concat(cycle(6,5));
 const cases=[
 ["same_rim_edge",[[0,1],[0,1]],true],["disjoint_rim_edges",[[0,1],[5,6]],true],["consecutive_rim_edges",[[0,1],[1,2]],false],["mixed_weight",[[0],[0,1]],false],["three_singletons",[[0],[1],[2]],false],["two_singletons",[[0],[2]],true],["four_digon_contacts",[[0,1],[0,1],[5,6],[5,6]],true],["five_digon_contacts",[[0,1],[0,1],[5,6],[5,6],[5,6]],false]
 ];
 const results=cases.map(([name,marks,expected])=>{const result=footprint(C,CE,marks);assert(result.possible===expected,name);return {name,marks,result}});
 function fixture(marks,edges){
  let n=12,E=CE.map(([a,b])=>[a+1,b+1]).concat(range(11).map(i=>[0,i+1]));
  const Z=marks.map(S=>{const z=n++;S.forEach(u=>E.push([z,u+1]));return z});
  for(const [a,b] of edges)E.push([Z[a],Z[b]]);
  for(let u=1;u<=11;u++){let d=E.filter(e=>e.includes(u)).length;while(d++<12)E.push([u,n++])}
  const end=n;for(let z=12;z<end;z++){let d=E.filter(e=>e.includes(z)).length;while(d++<12)E.push([z,n++])}
  return {n,edges:E};
 }
 const controls=[
 ["separated",[[0,1]],[],null],["three_contacts",[[0,1,2]],[],"boundary degree below ten"],["consecutive_saturated_pair",[[0,1],[1,2]],[[0,1]],"saturated clique footprint"],["saturated_path",[[0,1],[0,1],[0,1]],[[0,1],[1,2]],"saturated component not clique"]
 ].map(([name,marks,edges,type])=>{const z=scan(fixture(marks,edges));assert(z.clean_count===1,name);assert(type?z.violations.some(v=>v.type===type):!z.violations.length,name);return {name,n:z.n,clean:z.clean_count,violations:z.violations}});
 return {supportProfiles,alternativeMatchings,results,controls};
}
return {scan,footprint,test};
}
const api=library();module.exports=api;
if(require.main===module){const fs=require("fs"),a=process.argv.slice(2);console.log(JSON.stringify(a[0]==="--scan"?api.scan(JSON.parse(fs.readFileSync(a[1],"utf8"))):api.test(),null,2))}
